"""Member C: add hand-worked MLFQ and context-switch-cost answers."""
import pytest
from module3_mlfq import with_context_switch_cost
from process import Segment


@pytest.mark.skip(reason="TODO: implement with_context_switch_cost and fill in the expected result")
def test_context_switch_cost_inserts_overhead():
    sched = [Segment("P1", 0, 2), Segment("P2", 2, 4)]
    out = with_context_switch_cost(sched, cost=1)
    assert out[-1].end == 5
