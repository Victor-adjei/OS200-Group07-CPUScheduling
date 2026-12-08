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
