"""Member B: add hand-worked Round Robin and Priority answers from class."""
from module2_rr_priority import priority, round_robin
from process import Process


def test_round_robin_hand_worked():
    procs = [Process("P1", 0, 5), Process("P2", 0, 3)]
    schedule = round_robin(procs, quantum=2)
    assert schedule[-1].end == 8
    assert schedule[0].pid == "P1"


def test_priority_non_preemptive_hand_worked():
    procs = [
        Process("P1", 0, 4, priority=3),
        Process("P2", 1, 2, priority=1),
        Process("P3", 2, 3, priority=2),
    ]
    schedule = priority(procs, preemptive=False)
    assert schedule[-1].end == 9
    assert [s.pid for s in schedule] == ["P1", "P2", "P3"]
