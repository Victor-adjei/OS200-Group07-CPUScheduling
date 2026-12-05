"""Module 2: Round Robin and Priority with aging.

Owner: Member B  (put your real name here)
"""
from typing import List, Optional

from process import Process, Schedule


def round_robin(processes: List[Process], quantum: int = 4) -> Schedule:
    """Round Robin with a configurable time quantum.
    TODO: decide where a newly arrived process goes relative to the one that
    just used up its quantum, and document it in the README."""
    raise NotImplementedError


def priority(processes: List[Process], preemptive: bool = False,
             aging_interval: Optional[int] = None) -> Schedule:
    """Priority scheduling (lower number = higher priority).
    aging_interval: if set, every `aging_interval` time units a waiting
    process gets its priority number reduced by 1 (prevents starvation).
    TODO: implement non-preemptive first, then preemptive, then aging."""
    raise NotImplementedError
