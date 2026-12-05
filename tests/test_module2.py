"""Member B: add hand-worked Round Robin and Priority answers from class."""
import pytest
from module2_rr_priority import round_robin
from process import Process


@pytest.mark.skip(reason="TODO: implement round_robin and fill in your hand-worked answer")
def test_round_robin_hand_worked():
    procs = [Process("P1", 0, 5), Process("P2", 0, 3)]
    schedule = round_robin(procs, quantum=2)
    assert schedule[0].pid == "P1"
