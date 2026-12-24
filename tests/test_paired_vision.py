from contextlib import nullcontext
from types import SimpleNamespace as NS
import numpy as np
import pytest
from jittor_transformers_cuda._vision import _wrap


class X(np.ndarray):
    device=NS(type="cuda")
    requires_grad=False


class Output(dict):
    def __init__(self,x):
        super().__init__(last_hidden_state=x)
        self.last_hidden_state=x


class Encoder:
    training=True
    def modules(self):return [self]
    def parameters(self):return [self.param]
    def buffers(self):return []
    def forward(self,pixel_values,patch_attention_mask,**kwargs):
        self.batch=len(pixel_values)
        return Output(pixel_values+1)


@pytest.mark.parametrize("pairs",[1,3,5])
@pytest.mark.parametrize("change",["none","odd","image","mask","grad","param","dropout","hook","extra"])
def test_group_order_and_fallback(pairs,change):
    t=NS(Tensor=X,float32=np.float32,bool=np.bool_,no_grad=nullcontext,
         cat=lambda xs,dim:np.concatenate(xs,axis=dim))
    encoder=Encoder()
    encoder.param=NS(requires_grad=change=="param")
    x=np.arange(pairs*18,dtype='f').reshape(pairs,3,2,3)
    x=np.concatenate((x,x)).view(X)
    mask=np.ones((2*pairs,2,3),bool).view(X)
    if change=="odd":x,mask=x[:-1],mask[:-1]
    if change=="image":x[-1,0,0,0]+=1
    if change=="mask":mask[-1,0,0]=False
    if change=="grad":x.requires_grad=True
    if change=="dropout":encoder.p=.1
    if change=="hook":encoder._forward_hooks={1:object()}
    stats=dict(calls=0,images_saved=0,fallback=0)
    y=_wrap(encoder,t,stats)(pixel_values=x,patch_attention_mask=mask,return_dict=True,
                             output_attentions=change=="extra")
    assert encoder.batch==(pairs if change=="none" else len(x))
    assert stats["images_saved"]==(pairs if change=="none" else 0)
    np.testing.assert_array_equal(y.last_hidden_state,x+1)


@pytest.mark.parametrize("pairs",[1,3,5])
@pytest.mark.parametrize("change",["none","coordinate","pixel","param","dtype","odd","extra","dropout","hook"])
def test_packed_coordinate_reuse(pairs,change):
    class Packed(Encoder):
        def forward(self,pixel_values,pixel_position_ids,**kwargs):
            self.batch=len(pixel_values)
            return Output(pixel_values[pixel_position_ids[:,:,0]>=0])
    t=NS(Tensor=X,float32=np.float32,int64=np.int64,no_grad=nullcontext,
         cat=lambda xs,dim:np.concatenate(xs,axis=dim))
    e=Packed()
    e.param=NS(requires_grad=change=="param")
    x=np.arange(pairs*24,dtype='f').reshape(pairs,6,4)
    xy=np.zeros((pairs,6,2),dtype=np.int64)
    for i in range(pairs):xy[i,i+1:]=-1
    x,xy=[np.concatenate((v,v)).view(X) for v in (x,xy)]
    if change=="odd":x,xy=x[:-1],xy[:-1]
    if change=="coordinate":xy[-1,0,1]+=1
    if change=="pixel":x[-1,0,0]+=1
    if change=="dtype":xy=xy.astype(np.int32)
    if change=="dropout":e.p=.1
    if change=="hook":e._forward_hooks={1:object()}
    stats=dict(calls=0,images_saved=0,fallback=0)
    y=_wrap(e,t,stats,packed_positions=True)(pixel_values=x,pixel_position_ids=xy,
        return_dict=True,output_hidden_states=change=="extra")
    assert e.batch==(pairs if change=="none" else len(x))
    assert stats["images_saved"]==(pairs if change=="none" else 0)
    np.testing.assert_array_equal(y.last_hidden_state,x[xy[:,:,0]>=0])
    assert y["last_hidden_state"] is y.last_hidden_state


@pytest.mark.parametrize("config,options,hit",[
    (NS(return_dict=True),{},True),
    (NS(return_dict=False),{},False),
    (NS(return_dict=True),dict(return_dict=False),False),
    (NS(return_dict=True),dict(return_dict=None),False),
    (NS(return_dict=False),dict(return_dict=True),True),
    (NS(),{},False),
    (NS(return_dict=True,output_attentions=True),{},False),
    (NS(return_dict=True,output_hidden_states=True),{},False),
])
def test_coordinate_default_result_type(config,options,hit):
    from jittor_transformers_cuda._vision import _eligible
    t=NS(Tensor=X,float32=np.float32,int64=np.int64)
    e=Encoder()
    e.config=config
    e.param=NS(requires_grad=False)
    x=np.ones((2,3,7),np.float32).view(X)
    xy=np.zeros((2,3,2),np.int64).view(X)
    assert _eligible(e,x,xy,options,t,packed_positions=True) is hit


@pytest.mark.parametrize("side,shapes",[(3,[(6,9),(9,6),(3,3)]),(2,[(4,4),(8,4)]),(4,[(4,8)])])
def test_valid_grid_prefix(side,shapes):
    from jittor_transformers_cuda._vision import _grid_prefix
    length=side*side*10
    rows=np.full((len(shapes),length,2),-1,dtype=np.int64)
    for row,(h,w) in zip(rows,shapes):
        row[:h*w]=[(x,y) for y in range(h) for x in range(w)]
    assert _grid_prefix(rows,side)==max(h*w for h,w in shapes)
    for change in ("axis","gap","partial","extra","negative","duplicate","empty"):
        bad=rows.copy()
        if change=="axis":bad=bad[:,:,::-1]
        if change=="gap":bad[0,1]=-1
        if change=="partial":bad[0,1,1]=-1
        if change=="extra":bad[0,-1]=[1,3]
        if change=="negative":bad[0,-1]=-2
        if change=="duplicate":bad[0,1]=bad[0,0]
        if change=="empty":bad[0]=-1
        assert _grid_prefix(bad,side) is None
    assert _grid_prefix(rows[:,:-1],side) is None
    assert _grid_prefix(rows,None) is None
    assert _grid_prefix(rows.astype(np.float32),side) is None
