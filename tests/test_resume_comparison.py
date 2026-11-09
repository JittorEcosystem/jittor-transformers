"""Floating-point resume budgets never relax samples, counters or schedulers."""
import argparse
from pathlib import Path
import runpy
import sys

import numpy as np
import pytest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools/training'))
compare=runpy.run_path(str(ROOT/'tools/training/_hf_trainer_resume_runner.py'))['_compare']


@pytest.mark.parametrize('key,value',(
    ('sample_order',np.array([10**12],dtype=np.int64)),
    ('step/0001/optimizer/weight/step',np.array(2.,dtype=np.float32)),
    ('step/0001/scheduler/_last_lr/0000',np.array(.01,dtype=np.float64)),
))
def test_discrete_resume_state_is_exact_even_with_a_float_budget(tmp_path,key,value):
    left=tmp_path/'left.npz';right=tmp_path/'right.npz'
    np.savez(left,**{key:value});np.savez(right,**{key:value+1})
    with pytest.raises(SystemExit):
        compare(argparse.Namespace(left=str(left),right=str(right),atol=10.,rtol=1.))


def test_float_state_uses_the_declared_roundoff_budget(tmp_path):
    left=tmp_path/'left.npz';right=tmp_path/'right.npz'
    np.savez(left,**{'final/parameter/weight':np.array([.01],dtype=np.float32)})
    np.savez(right,**{'final/parameter/weight':np.array([.01000003],dtype=np.float32)})
    compare(argparse.Namespace(left=str(left),right=str(right),atol=1e-7,rtol=1e-6))
