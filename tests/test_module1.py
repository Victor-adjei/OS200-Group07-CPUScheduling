"""Member A: add hand-worked answers from class.
Template - fill in expected numbers you worked out on paper, then remove the skip.
"""
import pytest
from module1_fcfs_sjf import fcfs
from process import Process


@pytest.mark.skip(reason="TODO: implement fcfs and fill in your hand-worked answer")
def test_fcfs_hand_worked():
    procs = [Process("P1", 0, 5), Process("P2", 1, 3)]
    schedule = fcfs(procs)
    assert schedule[0].pid == "P1"
