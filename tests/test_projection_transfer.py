import json
import pytest
from tools.check_projection_transfer import inventory,compare


def test_transfer_inventory():
    cases=list(inventory())
    assert len(cases)==48
    assert len(set(cases))==len(cases)
    for dtype in ("float32","float16","bfloat16"):
        current=[x for x in cases if x[1]==dtype]
        assert sum(c[-1] for c in current)==1
        assert sum(c[-2] for c in current)==4
        assert {c[3][-1] for c in current if c[0]=="readout"}=={513,8195,49280}


def test_projection_compare_rejects_mixed_inputs(tmp_path):
    for arm in ("native","base","public"):
        with (tmp_path/(arm+".jsonl")).open("w") as f:
            for case in inventory():
                print(json.dumps(dict(case=case,arm=arm,inputs="equal",ms=1,errors={},calls={})),file=f)
    assert len(compare(tmp_path))==48
    file=tmp_path/"public.jsonl"
    file.write_text(file.read_text().replace("equal","other",1))
    with pytest.raises(AssertionError):
        compare(tmp_path)
