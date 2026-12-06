"""Module 1: FCFS and SJF / SRTF.

Owner: Member A  (Yeboah Victor Adjei)

Each function takes a list of Process and returns a Schedule (see process.py).
"""
from typing import List

from process import Process, Schedule, Segment


def fcfs(processes: List[Process]) -> Schedule:
    """First-Come First-Served: run in order of arrival, no preemption."""
    # 1. Sort the processes by arrival time; stable sorting keeps input order for ties.
    # 2. Keep one variable, `time`, for the current clock. Start it at 0.
    # 3. For each process in order:
    #      - it can't start before it has arrived, so start = max(time, arrival)
    #      - it runs for its burst, so end = start + burst
    #      - record Segment(pid, start, end)
    #      - move the clock: time = end
    # 4. Return the list of segments.
    time = 0
    segments = []
    for process in sorted(processes, key=lambda process: process.arrival):
        start = max(time, process.arrival)
        end = start + process.burst
        segments.append(Segment(process.pid, start, end))
        time = end
    return segments


def sjf(processes: List[Process]) -> Schedule:
    """Shortest Job First (non-preemptive): when CPU is free, pick the arrived
    process with the smallest burst. TODO: decide and document your tie-break rule."""
    raise NotImplementedError


def srtf(processes: List[Process]) -> Schedule:
    """Shortest Remaining Time First (preemptive SJF).
    TODO: merge consecutive segments of the same pid so the Gantt chart stays clean."""
    raise NotImplementedError
