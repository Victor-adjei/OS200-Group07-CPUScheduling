"""Shared data types. Everyone codes to this contract - do not change without telling the group.

Owner: Member C (shared work)

SCHEDULE FORMAT
---------------
Every algorithm returns a list of Segment(pid, start, end), in time order.
  * A gap between two segments means the CPU was idle.
  * A segment with pid == CS_PID is context-switch overhead (Module 3).
    It is NOT counted as process execution in metrics.
  * A process that is preempted simply appears in several segments.
"""
from dataclasses import dataclass
from typing import List, NamedTuple

CS_PID = "CS"  # reserved pid for context-switch overhead segments


@dataclass
class Process:
    pid: str
    arrival: int
    burst: int
    priority: int = 0  # lower number = higher priority (state this in your README)


class Segment(NamedTuple):
    pid: str
    start: int
    end: int


Schedule = List[Segment]
