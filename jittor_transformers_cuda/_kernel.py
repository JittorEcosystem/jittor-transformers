"""CUDA reduction for frozen FP32 RMS normalization."""
import math
from functools import lru_cache


def frozen_rms(x, w, eps, torch, jt, *, offset=False, power=False):
    """Frozen FP32 RMS normalization with a four-channel reduction."""
    d = x.shape[-1]
    eps = float(eps)
    unit = w is None
    if (not 0 < d <= 16384 or not 0 < x.numel() < 2**31 or x.numel() % d
            or x.device.type != "cuda" or x.dtype != torch.float32
            or x.requires_grad or not math.isfinite(eps) or eps < 0
            or (unit and (offset or not power))
            or (not unit and (tuple(w.shape) != (d,) or w.device != x.device
                              or w.dtype != torch.float32 or w.requires_grad))):
        raise ValueError("Expected compatible, frozen CUDA FP32 tensors")
    return _launch_rms(x, w, eps, jt, x.shape, offset)


def _launch_rms(x, w, eps, jt, shape, offset):
    """Internal launch after direct or model-scoped validation in this call."""
    unit = w is None
    d = shape[-1]
    operands = [x.contiguous()]
    if not unit:
        operands.append(w.contiguous())
    return jt.code(shape, 'float32', operands, backend='cuda', cuda_src=_source(
        int(d), eps, bool(unit), bool(offset), math.copysign(1., eps)
    )).detach()


@lru_cache(maxsize=128)
def _source(d, eps, unit, offset, sign):
    # Include the sign of zero in the key. Never retain operands or compiled handles.
    return r"""
__global__ void frozen_rms(const float *x,const float* w,float *y,float eps) {
    const int lane=threadIdx.x;
    const int base=blockIdx.x*CHANNELS;
    float partial[4]={0.f,0.f,0.f,0.f};
    if (CHANNELS <= 128) {
        // Short contiguous reductions accumulate strided elements per lane.
        for(int j=lane;j<CHANNELS;j+=blockDim.x) {
            float v=x[base+j];
            partial[0]=__fadd_rn(partial[0],__fmul_rn(v,v));
        }
    } else {
        // Align the groups of four within each row. Leading and trailing
        // scalars belong to the first accumulator, never to a neighboring row.
        const int shift=((unsigned long long)(x+base) >> 2) & 3;
        const int first=(4-shift)&3;
        const int end=CHANNELS-((CHANNELS-first)&3);
        if (lane>=shift && lane-shift<first) {
            float v=x[base+lane-shift];
            partial[0]=__fmul_rn(v,v);
        }
        for (int j=first+lane*4;j<end;j+=4*blockDim.x) {
            #pragma unroll
            for(int i=0;i<4;++i) {
                float v=x[base+j+i];
                partial[i]=__fadd_rn(partial[i],__fmul_rn(v,v));
            }
        }
        if (lane<CHANNELS-end) {
            float v=x[base+end+lane];
            partial[0]=__fadd_rn(partial[0],__fmul_rn(v,v));
        }
    }
    float sum=__fadd_rn(__fadd_rn(__fadd_rn(partial[0],partial[1]),partial[2]),partial[3]);
    __shared__ float buf[512];
    buf[lane]=sum;
    __syncthreads();
    for(int gap=blockDim.x/2;gap>=32;gap/=2){
        if(lane<gap)buf[lane]=__fadd_rn(buf[lane],buf[lane+gap]);
        __syncthreads();
    }
    if(lane>=32)return;
    sum=buf[lane];
    for (int k=1;k<32;k*=2) sum=__fadd_rn(sum,__shfl_down_sync(0xffffffffu,sum,k));
    const float mean=__fadd_rn(__fmul_rn(__shfl_sync(0xffffffffu,sum,0),1.f/CHANNELS.f),eps);
    const float inv=rsqrtf(mean);
    for(int j=lane;j<CHANNELS;j+=32) y[base+j]=UNIT ? __fmul_rn(x[base+j],inv) : __fmul_rn(OFFSET ? __fadd_rn(1.f,w[j]) : w[j],__fmul_rn(x[base+j],inv));
}
int rows=in0->num/CHANNELS;
int width=32;
const int groups=CHANNELS>128 ? CHANNELS/4 : CHANNELS;
int rows_per_block=1;
while(rows_per_block<16 && 2*rows_per_block<=rows)rows_per_block*=2;
while(2*width<=groups && 2*width*rows_per_block<=512)width*=2;
frozen_rms<<<rows,width>>>(in0_p,WEIGHT_PTR,out0_p,EPS);
CHECK(cudaGetLastError()==0);
""".replace("UNIT",str(unit).lower()).replace("WEIGHT_PTR","nullptr" if unit else "in1_p").replace('OFFSET',str(offset).lower()).replace('EPS', str(eps)+'f').replace('CHANNELS', str(d))
