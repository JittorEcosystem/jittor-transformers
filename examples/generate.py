"""Use official APIs in a verified candidate or independent reference runtime."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from _runtime import runtime_context

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--backend',choices=['jittor','torch'],default='jittor')
parser.add_argument('--device',choices=['cpu','cuda'],default='cpu')
parser.add_argument('--model',required=True,help='local checkpoint directory; no downloads')
parser.add_argument('--prompt',default='The capital of France is')
parser.add_argument('--max-new-tokens',type=int,default=16)
args=parser.parse_args()
model_path=Path(args.model).expanduser().resolve()
if not (model_path/'config.json').is_file():
    parser.error('--model must contain a local config.json and complete weights/tokenizer')
with runtime_context(args.backend,args.device) as (torch,device,identity):
    from transformers import AutoTokenizer,AutoModelForCausalLM
    tokenizer=AutoTokenizer.from_pretrained(str(model_path),local_files_only=True)
    model=AutoModelForCausalLM.from_pretrained(str(model_path),local_files_only=True,dtype=torch.float32).to(device).eval()
    inputs=tokenizer(args.prompt,return_tensors='pt').to(device)
    with torch.no_grad():
        output=model.generate(**inputs,max_new_tokens=args.max_new_tokens,do_sample=False)
    print(tokenizer.decode(output[0].tolist(),skip_special_tokens=True))
