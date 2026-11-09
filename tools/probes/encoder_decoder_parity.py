"""Compare encoder-decoder logits, all KV tensors and one cached decode.

Use independent environments to emit artifacts from identical benchmark weights,
then compare. Timing is intentionally left to bench_cuda.py.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import numpy as np

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import bench_cuda as bench
import _runtime


def snapshot(torch, output, device):
    result = {}
    def add(name, tensor):
        _runtime.check_tensor_device(tensor, device)
        result[name] = tensor.detach().cpu().numpy().copy()
    add('logits', output.logits)
    cache = output.past_key_values
    for side in ('self_attention_cache', 'cross_attention_cache'):
        for i, layer in enumerate(getattr(cache, side).layers):
            add(f'{side}/{i}/keys', layer.keys)
            add(f'{side}/{i}/values', layer.values)
    result['updated'] = np.array(sorted(cache.is_updated.items()), dtype=np.int64)
    return result


def emit(args):
    out = _runtime.outside_output(args.out)
    out.mkdir(parents=True)
    records = {}
    with _runtime.runtime_context(args.backend, args.device) as (torch, device, identity):
        import transformers as tf
        jt = sys.modules.get('jittor')
        precision = bench._configure_precision(torch, jt, args.device)
        if jt is not None:
            jt.flags.auto_graph_replay = 0
        for name in ('t5_seq2seq', 'whisper_forward'):
            case = bench.CASES[name]
            work = Path(args.workdir)
            meta = json.loads((work/'meta'/(name+'.json')).read_text())
            config = tf.AutoConfig.from_pretrained(work/'config'/name)
            model = getattr(tf, case['model_class'])(config)
            bench.load_weights(torch, model, work/'weights'/(name+'.safetensors'),
                               meta['weights_sha256'])
            model.eval().to(device)
            input_arrays, inputs = bench.load_inputs(torch, work/'inputs'/(name+'.npz'), device)
            if bench.l2_parity._input_digest(input_arrays) != meta['inputs_sha256']:
                raise AssertionError('input digest differs from oracle: '+name)
            runner = model
            saved, arrays = [], {}
            with torch.no_grad():
                for i in range(5):
                    feed = {key: inputs[key] for key in case['forward_inputs']}
                    for key in ('input_ids', 'decoder_input_ids'):
                        if key in feed:
                            feed[key] = (feed[key] + i) % config.vocab_size
                    if 'input_features' in feed:
                        feed['input_features'] = feed['input_features'] + i * 0.01
                    output = runner(**feed, use_cache=True)
                    _runtime.synchronize(torch, device)
                    current = snapshot(torch, output, device)
                    arrays.update({f'prefill/{i}/{key}': value for key, value in current.items()})
                    saved.append((output, current))
                for output, before in saved:
                    for key, value in snapshot(torch, output, device).items():
                        np.testing.assert_array_equal(value, before[key], err_msg='retained cache overwritten: '+key)
                cache = saved[-1][0].past_key_values
                max_positions = getattr(config, 'max_target_positions', None)
                if max_positions is not None and cache.get_seq_length() >= max_positions:
                    # The benchmark fills Whisper's position table. Exercise its
                    # public crop before one more decode, on both runtimes.
                    cache.self_attention_cache.crop(max_positions - 1)
                feed['decoder_input_ids'] = (feed['decoder_input_ids'][:, :1] + 1) % config.vocab_size
                continued = model(**feed, past_key_values=cache, use_cache=True)
                arrays.update({f'decode/{key}': value for key, value in snapshot(torch, continued, device).items()})
            np.savez(out/(name+'.npz'), **arrays)
            records[name] = {'status': 'completed', 'arrays': len(arrays),
                             'weights_sha256': meta['weights_sha256'], 'inputs_sha256': meta['inputs_sha256'],
                             'precision': precision, 'identity': bench._identity_record(identity),
                             'cuda_graphs_disabled': True,
                             'sha256': hashlib.sha256((out/(name+'.npz')).read_bytes()).hexdigest()}
            print(name, records[name]['arrays'], 'CUDA Graph disabled', flush=True)
    (out/'summary.json').write_text(json.dumps(records, indent=2)+'\n')


def compare(args):
    report = {}
    roots = [Path(args.reference), Path(args.candidate)]
    summaries = [json.loads((root/'summary.json').read_text()) for root in roots]
    for name in ('t5_seq2seq', 'whisper_forward'):
        reference, candidate = (summary[name] for summary in summaries)
        for field in ('weights_sha256', 'inputs_sha256'):
            if reference[field] != candidate[field]:
                raise AssertionError('different '+field+': '+name)
        for field in ('device', 'matmul_allow_tf32', 'cudnn_allow_tf32', 'matmul_precision'):
            if reference['precision'][field] != candidate['precision'][field]:
                raise AssertionError('different precision '+field+': '+name)
        for root, record in zip(roots, (reference, candidate)):
            digest = hashlib.sha256((root/(name+'.npz')).read_bytes()).hexdigest()
            if record['status'] != 'completed' or digest != record['sha256']:
                raise AssertionError('incomplete or altered artifact: '+str(root))
        left = np.load(Path(args.reference)/(name+'.npz'))
        right = np.load(Path(args.candidate)/(name+'.npz'))
        if set(left.files) != set(right.files):
            raise AssertionError('missing outputs: '+name)
        maximum = 0.
        for key in left.files:
            a, b = left[key], right[key]
            if a.shape != b.shape or a.dtype != b.dtype:
                raise AssertionError('shape or dtype mismatch: '+name+'/'+key)
            if not np.isfinite(a).all() or not np.isfinite(b).all():
                raise AssertionError('nonfinite outputs: '+name+'/'+key)
            np.testing.assert_allclose(b, a, rtol=1e-4, atol=1e-4, equal_nan=False,
                                       err_msg=name+'/'+key)
            maximum = max(maximum, float(np.abs(a.astype(np.float64)-b).max(initial=0)))
        report[name] = {'arrays': len(left.files), 'max_abs_error': maximum, 'passed': True}
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    run = sub.add_parser('emit')
    run.add_argument('--backend', choices=('jittor', 'torch'), required=True)
    run.add_argument('--device', choices=('cpu', 'cuda'), default='cuda')
    run.add_argument('--workdir', required=True)
    run.add_argument('--out', required=True)
    check = sub.add_parser('compare')
    check.add_argument('--reference', required=True)
    check.add_argument('--candidate', required=True)
    args = parser.parse_args()
    (emit if args.command == 'emit' else compare)(args)
