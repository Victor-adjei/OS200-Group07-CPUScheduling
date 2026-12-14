import json

import pytest

from loader import load_processes


def test_loads_csv_with_default_priority(tmp_path):
    f = tmp_path / "p.csv"
    f.write_text("pid,arrival,burst\nP1,0,5\n")
    procs = load_processes(str(f))
    assert procs[0].pid == "P1"
    assert procs[0].priority == 0


def test_loads_json(tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps([{"pid": "P1", "arrival": 0, "burst": 3, "priority": 2}]))
    p = load_processes(str(f))[0]
    assert (p.arrival, p.burst, p.priority) == (0, 3, 2)


def test_rejects_zero_burst(tmp_path):
    f = tmp_path / "bad.csv"
    f.write_text("pid,arrival,burst,priority\nP1,0,0,1\n")
    with pytest.raises(ValueError):
        load_processes(str(f))
