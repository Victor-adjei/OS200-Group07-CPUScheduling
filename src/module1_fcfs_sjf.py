"""Module 1: FCFS and SJF / SRTF.

Owner: Member A  (put your real name here)

Each function takes a list of Process and returns a Schedule (see process.py).
"""
from typing import List

from process import Process, Schedule


def fcfs(processes: List[Process]) -> Schedule:
    """First-Come First-Served: run in order of arrival, no preemption.
    TODO: handle idle gaps when no process has arrived yet."""
    raise NotImplementedError


def sjf(processes: List[Process]) -> Schedule:
    """Shortest Job First (non-preemptive): when CPU is free, pick the arrived
    process with the smallest burst. TODO: decide and document your tie-break rule."""
    raise NotImplementedError


def srtf(processes: List[Process]) -> Schedule:
    """Shortest Remaining Time First (preemptive SJF).
    TODO: merge consecutive segments of the same pid so the Gantt chart stays clean."""
    raise NotImplementedError
