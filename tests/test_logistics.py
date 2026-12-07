import pytest
import fullstack.logistics as mod

CASES = [
    ("lgs_carrier_mapping", (1,)),
    ("lgs_timezone_convert", (1,)),
    ("lgs_node_dedup", (1,)),
    ("lgs_exception_block", (1,)),
    ("lgs_timeline_sort", (1,)),
    ("lgs_incremental_merge", (1,)),
    ("load_logistics", (1,)),
    ("build_logistics", (1,)),
    ("render_logistics", (1,)),
    ("validate_logistics", (1,)),
    ("metrics_logistics", (1,)),
    ("audit_logistics", (1,)),
    ("fallback_logistics", (1,)),
    ("determinism_logistics", (1,)),
    ("replay_logistics", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
