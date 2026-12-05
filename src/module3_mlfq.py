"""Module 3: MLFQ and context-switch cost.

Owner: Member C  (put your real name here)
"""
from typing import List, Optional

from process import Process, Schedule


def mlfq(processes: List[Process], quanta: Optional[List[int]] = None,
         boost_interval: Optional[int] = None) -> Schedule:
    """Multi-Level Feedback Queue.
    quanta: time quantum for each queue level, e.g. [2, 4, 8]; the last level is FCFS.
    boost_interval: if set, move everything back to the top queue every N units.
    TODO: new processes enter the top queue; using a full quantum demotes."""
    raise NotImplementedError


def with_context_switch_cost(schedule: Schedule, cost: int) -> Schedule:
    """Take a finished schedule and insert `cost` units of overhead (pid=CS_PID)
    between consecutive segments of DIFFERENT processes, shifting later segments.
    TODO: this lets you compare every algorithm with and without switching cost."""
    raise NotImplementedError
