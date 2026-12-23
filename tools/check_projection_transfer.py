"""Measure public frozen expansion and readout routes. No model-specific kernels."""
import hashlib
import json
import sys
from pathlib import Path
from contextlib import nullcontext
from statistics import median
from time import perf_counter

# Historical probe96, then independent expansion dimensions and output projections.
ORIGINAL=[(4,256,2048,6144),(8,128,2048,6144),(2,512,2048,6144),
          (4,255,2048,6144),(3,256,2048,6144),(4,256,2048,8192),
          (1,31,768,2048),(5,63,1024,3072),(7,127,1536,4096),(16,193,768,2048),
          (1,257,2304,6144),(2,511,3072,8192),(1,513,4096,11008),(1,1024,768,2048)]
NEW=[(1,63,320,1008),(3,257,512,1408),(5,255,384,1088),(1,513,640,2304)]
HEADS=[(3,31,320,513),(5,63,512,8195),(1,257,768,49280)]


def inventory():
    for dtype in ("float32","float16","bfloat16"):
        for i,shape in enumerate(ORIGINAL+NEW):
            if dtype!="float32" and i<14 and i not in (3,4,5,6,10):
                continue
            yield "expansion",dtype,5301+i,shape,i>=14,False
        for i,shape in enumerate(HEADS):
            yield "readout",dtype,5501+i,shape,False,False
        yield "expansion",dtype,5601,NEW[0],False,True


def measure(torch,jt,arm,case,scratch):
    import numpy as np
    route,dtype,seed,shape,strided,bias=case
    b,n,d,v=shape
    rng=np.random.default_rng(seed)
    typ=getattr(torch,dtype)
    dig=hashlib.sha256()
    def random(size,scale=1):
        a=rng.standard_normal(size,dtype=np.float32)*np.float32(scale)
        dig.update(memoryview(a))
        return torch.tensor(a,device="cuda",dtype=typ)
    x=random((b,d,n)).transpose(1,2) if strided else random((b,n,d))
    w=random((v,d),d**-.5)
    def linear(weight):
        layer=torch.nn.Linear(weight.shape[1],weight.shape[0],bias=False)
        layer.weight=torch.nn.Parameter(weight,requires_grad=False)
        if bias:
            layer.bias=torch.nn.Parameter(random((weight.shape[0],)),requires_grad=False)
        return layer
    layer=linear(w)
    backward=route=="readout"
    class Block(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.project=layer
            if not backward:
                self.other=linear(w)
                self.restore=linear(w.transpose(0,1).contiguous())
        def get_output_embeddings(self):
            return self.project
    model=Block()
    if backward:
        x.requires_grad_(True)
        upstream=random((b,n,v),v**-.5)
    if arm=="public":
        from jittor_transformers_cuda import linear_projections
        scope=linear_projections(model,expansions=not backward,readout=backward)
    else:
        scope=nullcontext({})
    def sync():
        if jt:
            jt.sync_all(True)
        else:
            torch.cuda.synchronize()
    with scope as calls:
        warm,times=[],[]
        sync()
        for i in range(15):
            if backward:
                x.grad=None
            start=perf_counter()
            y=model.project(x)
            if backward:
                y.backward(upstream)
                dx=x.grad
                if jt:
                    dx.sync()
            if jt:
                y.sync()
            sync()
            (warm if i<5 else times).append(1000*(perf_counter()-start))
        values={"y":y}
        if backward:
            values["dx"]=dx
        check={}
        for k,tensor in values.items():
            arr=tensor.detach().float().cpu().numpy().copy()
            assert arr.shape==((b,n,v) if k=="y" else (b,n,d)) and np.isfinite(arr).all()
            p=scratch/f"{seed}-{dtype}-{k}.npy"
            if arm=="native":
                np.save(p,arr)
            ref=np.load(p,mmap_mode="r")
            assert arr.shape==ref.shape
            diff=np.abs(arr-ref)
            check[k]=dict(max_abs=float(diff.max()),outside=int((diff>1e-5+1e-4*np.abs(ref)).sum()),
                          unequal=int(np.count_nonzero(diff)))
        assert calls.get(route,0)==(15 if arm=="public" and dtype=="float32" and not bias else 0),calls
    return dict(case=case,arm=arm,inputs=dig.hexdigest(),warm_ms=warm,times_ms=times,
                ms=median(times),calls=calls,errors=check)


def compare(folder):
    groups=[]
    for arm in ("native","base","public"):
        rows=[json.loads(x) for x in (folder/(arm+".jsonl")).read_text().splitlines()]
        assert len(rows)==len(list(inventory()))
        groups.append(rows)
    result=[]
    for case,a,b,c in zip(inventory(),*groups,strict=True):
        assert a["case"]==b["case"]==c["case"]==json.loads(json.dumps(case))
        assert a["inputs"]==b["inputs"]==c["inputs"]
        assert [r["arm"] for r in (a,b,c)]==["native","base","public"]
        result.append(dict(case=case,A_over_C=a["ms"]/c["ms"],B_over_C=b["ms"]/c["ms"],
                           outside=[sum(x["outside"] for x in r["errors"].values()) for r in (b,c)],
                           hits=c["calls"].get(case[0],0)))
    return result


if __name__=="__main__":
    arm,out,scratch=sys.argv[1:]
    if arm=="compare":
        print(json.dumps(compare(Path(out)),indent=2))
        sys.exit()
    import torch
    jt=None
    if arm!="native":
        import jittor as jt
    else:
        assert "jittor" not in sys.modules
    with jt.runtime.scope(use_cuda=1,backend_fallback="error") if jt else nullcontext():
        torch.set_num_threads(2)
        torch.backends.cuda.matmul.allow_tf32=False
        torch.backends.cudnn.allow_tf32=False
        with (Path(out)/(arm+".jsonl")).open("x") as stream:
            for case in inventory():
                row=measure(torch,jt,arm,case,Path(scratch))
                if jt:
                    assert jt.core.backend_fallback_count()==0
                print(json.dumps(row),file=stream,flush=True)
