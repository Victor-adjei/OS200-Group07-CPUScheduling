"""Module 1 tests (Member A: Yeboah Victor Adjei).

Hand-worked answers, checked against FCFS rules:
  Idle-gap example: P1 (arr 0, burst 5), P2 (arr 1, burst 3), P3 (arr 10, burst 2)
    schedule: P1 0-5, P2 5-8, idle 8-10, P3 10-12
    waiting: 0, 4, 0   turnaround: 5, 7, 2

  basic.csv: P1 (0,8), P2 (1,4), P3 (2,9), P4 (3,5)
    schedule: P1 0-8, P2 8-12, P3 12-21, P4 21-26
    waiting: 0, 7, 10, 18       -> average 8.75
    turnaround: 8, 11, 19, 23   -> average 15.25
"""
import os

import pytest

from loader import load_processes
from metrics import compute_metrics
from module1_fcfs_sjf import fcfs
from process import Process, Segment

DATA = os.path.join(os.path.dirname(__file__), "..", "data")


def test_fcfs_idle_gap():
    procs = [Process("P1", 0, 5), Process("P2", 1, 3), Process("P3", 10, 2)]
    schedule = fcfs(procs)
    assert schedule == [Segment("P1", 0, 5), Segment("P2", 5, 8), Segment("P3", 10, 12)]
    m = compute_metrics(procs, schedule)
    assert m["per_process"]["P2"]["waiting"] == 4
    assert m["avg_waiting"] == pytest.approx(4 / 3)
    assert m["avg_turnaround"] == pytest.approx(14 / 3)


def test_fcfs_basic_csv():
    procs = load_processes(os.path.join(DATA, "basic.csv"))
    schedule = fcfs(procs)
    assert schedule == [
        Segment("P1", 0, 8),
        Segment("P2", 8, 12),
        Segment("P3", 12, 21),
        Segment("P4", 21, 26),
    ]
    m = compute_metrics(procs, schedule)
    assert m["avg_waiting"] == 8.75
    assert m["avg_turnaround"] == 15.25