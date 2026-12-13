"""Member B: add hand-worked Round Robin and Priority answers from class."""
import pytest

from module2_rr_priority import priority, round_robin
from process import Process, Segment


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


def test_round_robin_arrivals_at_quantum_end_go_before_preempted_process():
    procs = [Process("P1", 0, 4), Process("P2", 2, 1)]
    schedule = round_robin(procs, quantum=2)
    assert schedule == [
        Segment("P1", 0, 2),
        Segment("P2", 2, 3),
        Segment("P1", 3, 5),
    ]


def test_round_robin_preserves_idle_gap_before_first_arrival():
    schedule = round_robin([Process("P1", 3, 1)], quantum=2)
    assert schedule == [Segment("P1", 3, 4)]


def test_round_robin_rejects_non_positive_quantum():
    with pytest.raises(ValueError, match="quantum must be greater than 0"):
        round_robin([Process("P1", 0, 1)], quantum=0)


def test_preemptive_priority_preempts_for_higher_priority_arrival():
    procs = [
        Process("P1", 0, 4, priority=3),
        Process("P2", 1, 1, priority=1),
    ]
    schedule = priority(procs, preemptive=True)
    assert schedule == [
        Segment("P1", 0, 1),
        Segment("P2", 1, 2),
        Segment("P1", 2, 5),
    ]


def test_priority_aging_can_change_the_next_process_selected():
    procs = [
        Process("P0", 0, 3, priority=0),
        Process("P1", 0, 1, priority=3),
        Process("P2", 1, 1, priority=2),
    ]
    schedule = priority(procs, aging_interval=1)
    assert schedule == [
        Segment("P0", 0, 3),
        Segment("P1", 3, 4),
        Segment("P2", 4, 5),
    ]
