"""Module 2: Round Robin and Priority with aging.

Owner: Tetteh Obenewaah Dede Faustina (227IT01001417)
Email: faustinaobenewaah@gmail.com
"""
from collections import deque
from typing import List, Optional

from process import Process, Schedule, Segment


def round_robin(processes: List[Process], quantum: int = 4) -> Schedule:
    """Round Robin with a configurable time quantum.

    Tie-breaking rule: when a process uses its full quantum and new processes
    arrive at the same tick, newly arrived processes are enqueued first in
    arrival/PID order, and the preempted process is placed at the back of the
    ready queue. Document this tie-breaking order in README.md.
    """
    if quantum <= 0:
        raise ValueError("quantum must be greater than 0")

    schedule: Schedule = []
    remaining = {p.pid: p.burst for p in processes}
    unarrived = sorted(processes, key=lambda p: (p.arrival, p.pid))
    ready: deque[Process] = deque()
    time = 0
    idx = 0
    n = len(unarrived)

    def enqueue_arrivals(up_to_time: int) -> None:
        nonlocal idx
        while idx < n and unarrived[idx].arrival <= up_to_time:
            ready.append(unarrived[idx])
            idx += 1

    while idx < n or ready:
        if not ready:
            time = max(time, unarrived[idx].arrival)
            enqueue_arrivals(time)

        current = ready.popleft()
        run_for = min(quantum, remaining[current.pid])
        start = time
        end = time + run_for
        schedule.append(Segment(current.pid, start, end))
        remaining[current.pid] -= run_for
        time = end

        enqueue_arrivals(time)

        if remaining[current.pid] > 0:
            ready.append(current)

    return schedule


def priority(processes: List[Process], preemptive: bool = False,
             aging_interval: Optional[int] = None) -> Schedule:
    """Priority scheduling (lower number = higher priority).

    aging_interval: if set, every `aging_interval` time units a waiting
    process gets its priority number reduced by 1 (minimum 0).
    """
    schedule: Schedule = []
    remaining = {p.pid: p.burst for p in processes}
    effective_prio = {p.pid: p.priority for p in processes}
    wait_ticks = {p.pid: 0 for p in processes}
    unarrived = sorted(processes, key=lambda p: (p.arrival, p.pid))
    ready: List[Process] = []
    time = 0
    idx = 0
    n = len(unarrived)
    active: Optional[Process] = None

    while idx < n or ready or active is not None:
        while idx < n and unarrived[idx].arrival <= time:
            ready.append(unarrived[idx])
            wait_ticks[unarrived[idx].pid] = 0
            idx += 1

        if active is None and not ready:
            time = unarrived[idx].arrival
            continue

        if active is not None:
            if not preemptive:
                chosen = active
            else:
                candidates = ready + [active]
                chosen = min(candidates, key=lambda p: (effective_prio[p.pid], p.arrival, p.pid))
                if chosen.pid != active.pid:
                    ready.append(active)
                    wait_ticks[active.pid] = 0
                    ready.remove(chosen)
                    active = chosen
        else:
            chosen = min(ready, key=lambda p: (effective_prio[p.pid], p.arrival, p.pid))
            ready.remove(chosen)
            active = chosen

        seg_start = time
        seg_end = time + 1
        if schedule and schedule[-1].pid == active.pid and schedule[-1].end == seg_start:
            schedule[-1] = Segment(active.pid, schedule[-1].start, seg_end)
        else:
            schedule.append(Segment(active.pid, seg_start, seg_end))

        remaining[active.pid] -= 1
        time = seg_end

        for p in ready:
            wait_ticks[p.pid] += 1
            if aging_interval and aging_interval > 0 and wait_ticks[p.pid] >= aging_interval:
                effective_prio[p.pid] = max(0, effective_prio[p.pid] - 1)
                wait_ticks[p.pid] = 0

        if remaining[active.pid] == 0:
            active = None

    return schedule
