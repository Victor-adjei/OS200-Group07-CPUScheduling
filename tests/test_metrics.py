"""Checks the shared metrics code against hand-worked schedules.
Hand work 1: P1 (arr 0, burst 3) runs 0-3; P2 (arr 1, burst 2) runs 3-5.
  P1: turnaround 3, waiting 0, response 0
  P2: turnaround 4, waiting 2, response 2
"""
from metrics import compute_metrics
from process import Process, Segment


def test_hand_worked_fcfs():
    procs = [Process("P1", 0, 3), Process("P2", 1, 2)]
    sched = [Segment("P1", 0, 3), Segment("P2", 3, 5)]
    m = compute_metrics(procs, sched)
    assert m["per_process"]["P1"]["waiting"] == 0
    assert m["per_process"]["P2"]["waiting"] == 2
    assert m["avg_turnaround"] == 3.5
    assert m["avg_response"] == 1.0
    assert m["context_switches"] == 1


def test_preempted_process_counts_waiting_once():
    # P1 runs 0-2, P2 runs 2-4, P1 runs 4-6  (P1 burst 4, P2 burst 2, both arrive at 0)
    procs = [Process("P1", 0, 4), Process("P2", 0, 2)]
    sched = [Segment("P1", 0, 2), Segment("P2", 2, 4), Segment("P1", 4, 6)]
    m = compute_metrics(procs, sched)
    assert m["per_process"]["P1"]["waiting"] == 2   # turnaround 6 - burst 4
    assert m["per_process"]["P2"]["response"] == 2
