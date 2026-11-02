"""Measure selected official API workloads; results are not support claims."""
import argparse
import json
from pathlib import Path
from _measure import measure
from _runtime import runtime_context, check_tensor_device, synchronize, outside_output

def make_step(torch, selected, args):
    from transformers import AutoModelForCausalLM, AutoModelForSequenceClassification
    model_path=Path(args.model).expanduser().resolve()
    if not (model_path/'config.json').is_file():
        raise ValueError('--model must be a local checkpoint directory; downloads are disabled')
    factory=AutoModelForSequenceClassification if args.task=='classification' else AutoModelForCausalLM
    model=factory.from_pretrained(str(model_path),local_files_only=True,dtype=getattr(torch,args.dtype)).to(selected).eval()
    for parameter in model.parameters():
        check_tensor_device(parameter,selected)
    inputs=torch.randint(0,model.config.vocab_size,(args.batch_size,args.input_tokens),device=selected)
    check_tensor_device(inputs,selected)
    mask=torch.ones_like(inputs)
    if args.task=='generate':
        def step():
            result=model.generate(input_ids=inputs,attention_mask=mask,do_sample=False,
                                  min_new_tokens=args.output_tokens,max_new_tokens=args.output_tokens,
                                  pad_token_id=model.config.eos_token_id)
            check_tensor_device(result,selected)
            if result.shape[1]!=args.input_tokens+args.output_tokens:
                raise RuntimeError('generation length differs from requested benchmark workload')
            return result
    else:
        def step():
            result=model(input_ids=inputs,attention_mask=mask).logits
            check_tensor_device(result,selected)
            return result
    return step

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--backend',choices=['jittor','torch'],required=True)
    parser.add_argument('--device',choices=['cpu','cuda'],default='cpu')
    parser.add_argument('--task',choices=['prefill', 'generate', 'classification'],default=['prefill', 'generate', 'classification'][0])
    parser.add_argument('--warmup',type=int,default=3)
    parser.add_argument('--iterations',type=int,default=10)
    parser.add_argument('--seed',type=int,default=7)
    parser.add_argument('--output',required=True)
    parser.add_argument('--model',required=True)
    parser.add_argument('--dtype',choices=['float32','float16','bfloat16'],default='float32')
    parser.add_argument('--batch-size',type=int,default=1)
    parser.add_argument('--input-tokens',type=int,default=32)
    parser.add_argument('--output-tokens',type=int,default=16)
    args=parser.parse_args()
    if args.warmup<0 or args.iterations<1:
        parser.error('warmup >= 0 and iterations >= 1 are required')
    for key in ('batch_size','input_tokens','output_tokens','samples','classes'):
        if hasattr(args,key) and getattr(args,key)<1:
            parser.error(key+' must be positive')
    output=outside_output(args.output)
    record=dict(schema_version=1,configuration=vars(args),status='running',measurement='Synchronized steady-state API calls; excludes model load, input creation and warmup; no peak-memory or cold-start measurement.')
    try:
        with runtime_context(args.backend,args.device) as (torch,selected,identity):
            record['runtime']=identity
            torch.manual_seed(args.seed)
            with torch.no_grad():
                step=make_step(torch,selected,args)
                result=measure(step,lambda:synchronize(torch,args.device),args.warmup,args.iterations)
            units=(args.batch_size*(args.output_tokens if args.task=='generate' else args.input_tokens)
                   if hasattr(args,'batch_size') else args.samples)
            result['units_per_second']=units*args.iterations/result['total_seconds']
            result['unit']='tokens' if hasattr(args,'batch_size') else 'samples'
            record['measurement_result']=result
        record['status']='completed'
    except Exception as error:
        record.update(status='failed',error=type(error).__name__+': '+str(error))
        record.pop('measurement_result',None)
        raise
    finally:
        with output.open('x') as handle:
            handle.write(json.dumps(record,indent=2)+'\n')

if __name__=='__main__':
    main()
