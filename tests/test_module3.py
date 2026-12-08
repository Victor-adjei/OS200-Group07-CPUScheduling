"""Member C: hand-worked MLFQ and context-switch-cost answers."""
from module3_mlfq import mlfq, with_context_switch_cost
from process import Process, Segment


def test_context_switch_cost_inserts_overhead():
    sched = [Segment("P1", 0, 2), Segment("P2", 2, 4)]
    out = with_context_switch_cost(sched, cost=1)

    assert out == [
        Segment("P1", 0, 2),
        Segment("CS", 2, 3),
        Segment("P2", 3, 5),
    ]


def test_mlfq_starts_at_top_queue():
    procs = [Process("P1", 0, 3), Process("P2", 0, 1)]
    sched = mlfq(procs, quanta=[2, 4, 8])

    assert sched[0].pid == "P1"
    assert sum(segment.end - segment.start for segment in sched) == 4


def test_mlfq_arrival_waits_for_quantum_end():
    # P2 arrives exactly when P1's top-queue quantum (2) ends.
    procs = [Process("P1", 0, 4), Process("P2", 2, 2)]
    assert mlfq(procs, quanta=[2, 4]) == [
        Segment("P1", 0, 2),
        Segment("P2", 2, 4),
        Segment("P1", 4, 6),
    ]


def test_mlfq_same_level_arrival_does_not_preempt():
    # P2 arrives at 1 into the same queue; P1 keeps running to quantum end.
    procs = [Process("P1", 0, 6), Process("P2", 1, 2)]
    assert mlfq(procs, quanta=[2, 4, 8]) == [
        Segment("P1", 0, 2),
        Segment("P2", 2, 4),
        Segment("P1", 4, 8),
    ]
