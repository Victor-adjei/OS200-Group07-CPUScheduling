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
from module1_fcfs_sjf import fcfs, sjf, srtf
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


def test_sjf_basic_csv():
    # Hand-worked: P1 0-8, P2 8-12, P4 12-17, P3 17-26
    procs = load_processes(os.path.join(DATA, "basic.csv"))
    schedule = sjf(procs)
    assert schedule == [
        Segment("P1", 0, 8),
        Segment("P2", 8, 12),
        Segment("P4", 12, 17),
        Segment("P3", 17, 26),
    ]
    m = compute_metrics(procs, schedule)
    assert m["avg_waiting"] == 7.75
    assert m["avg_turnaround"] == 14.25


def test_sjf_tie_break_earlier_arrival_first():
    # Rule: smallest burst wins; on a tie, the earlier arrival goes first.
    # At time 4, P2 and P3 both have burst 2, and P2 arrived earlier.
    procs = [Process("P1", 0, 4), Process("P3", 2, 2), Process("P2", 1, 2)]
    schedule = sjf(procs)
    assert schedule == [Segment("P1", 0, 4), Segment("P2", 4, 6), Segment("P3", 6, 8)]


def test_sjf_idle_gap():
    procs = [Process("P1", 0, 2), Process("P2", 5, 3)]
    schedule = sjf(procs)
    assert schedule == [Segment("P1", 0, 2), Segment("P2", 5, 8)]


def test_srtf_basic_csv():
    # Hand-worked: P1 0-1, P2 1-5, P4 5-10, P1 10-17, P3 17-26
    procs = load_processes(os.path.join(DATA, "basic.csv"))
    schedule = srtf(procs)
    assert schedule == [
        Segment("P1", 0, 1),
        Segment("P2", 1, 5),
        Segment("P4", 5, 10),
        Segment("P1", 10, 17),
        Segment("P3", 17, 26),
    ]
    m = compute_metrics(procs, schedule)
    assert m["avg_waiting"] == 6.5
    assert m["avg_turnaround"] == 13.0


def test_srtf_tie_does_not_preempt():
    # At time 1, P1 has 3 left and P2 (burst 3) arrives: a tie, so P1 keeps running.
    procs = [Process("P1", 0, 4), Process("P2", 1, 3)]
    schedule = srtf(procs)
    assert schedule == [Segment("P1", 0, 4), Segment("P2", 4, 7)]


def test_srtf_idle_gap():
    procs = [Process("P1", 0, 2), Process("P2", 5, 3)]
    schedule = srtf(procs)
    assert schedule == [Segment("P1", 0, 2), Segment("P2", 5, 8)]


def test_srtf_multiple_preemptions():
    procs = load_processes(os.path.join(DATA, "preemption_chain.csv"))
    schedule = srtf(procs)
    assert schedule == [
        Segment("P1", 0, 1), Segment("P2", 1, 2), Segment("P3", 2, 3),
        Segment("P4", 3, 5), Segment("P3", 5, 8), Segment("P2", 8, 13),
        Segment("P1", 13, 20),
    ]
    m = compute_metrics(procs, schedule)
    assert m["avg_waiting"] == 5.0
    assert m["avg_turnaround"] == 10.0


def test_srtf_edge_case_csv():
    # Idle gap at the start, short jobs interrupt the long P1, and at time 30
    # P5 ties with P1's remaining time (1), so P1 is not interrupted.
    procs = load_processes(os.path.join(DATA, "edge_case.csv"))
    schedule = srtf(procs)
    assert schedule == [
        Segment("P1", 5, 6), Segment("P2", 6, 8), Segment("P3", 8, 10),
        Segment("P4", 10, 12), Segment("P1", 12, 31), Segment("P5", 31, 32),
    ]
    m = compute_metrics(procs, schedule)
    assert m["avg_waiting"] == 2.0
    assert m["avg_turnaround"] == pytest.approx(7.4)