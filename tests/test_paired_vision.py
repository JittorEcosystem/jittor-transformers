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
