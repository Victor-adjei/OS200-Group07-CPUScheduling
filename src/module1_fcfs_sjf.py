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
    """Shortest Job First (non-preemptive).
    Tie-break: smallest burst, then earliest arrival, then input order."""
    waiting = list(processes)   # processes that have not run yet (a copy, so the input is untouched)
    time = 0                    # the CPU clock
    schedule = []

    while waiting:
        # Which waiting processes have already arrived by now?
        arrived = [p for p in waiting if p.arrival <= time]

        if not arrived:
            # CPU is idle: jump the clock to the next arrival and look again
            time = min(p.arrival for p in waiting)
            continue

        # Pick the shortest burst; ties go to the earlier arrival
        chosen = min(arrived, key=lambda p: (p.burst, p.arrival))

        end = time + chosen.burst
        schedule.append(Segment(chosen.pid, time, end))
        time = end              # it runs to completion (no preemption)
        waiting.remove(chosen)

    return schedule


def srtf(processes: List[Process]) -> Schedule:
    """Shortest Remaining Time First (preemptive SJF).
    Tie-break: smallest remaining time, then earliest arrival.
    A tie never interrupts the running process."""
    remaining = {p.pid: p.burst for p in processes}
    time = 0
    schedule = []

    while any(remaining.values()):
        ready = [
            p for p in processes
            if p.arrival <= time and remaining[p.pid] > 0
        ]

        if not ready:
            time = min(p.arrival for p in processes if remaining[p.pid] > 0)
            continue

        chosen = min(
            ready,
            key=lambda p: (remaining[p.pid], p.arrival),
        )

        if schedule and schedule[-1].pid == chosen.pid and schedule[-1].end == time:
            previous = schedule[-1]
            schedule[-1] = Segment(previous.pid, previous.start, time + 1)
        else:
            schedule.append(Segment(chosen.pid, time, time + 1))

        remaining[chosen.pid] -= 1
        time += 1

    return schedule
