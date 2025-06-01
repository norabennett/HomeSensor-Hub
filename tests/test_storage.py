from pathlib import Path
from hshub.storage import JSONLStore, Reading


def test_append_and_tail(tmp_path: Path):
    s = JSONLStore(tmp_path)
    s.append([Reading(sensor="s1", kind="temp", value=21.5)])
    s.append([Reading(sensor="s1", kind="hum", value=45)])
    out = s.tail(2)
    assert len(out) == 2
    assert out[0]["sensor"] == "s1"

