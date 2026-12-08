"""Module 3: MLFQ and context-switch cost.

Owner: Member C
"""
from typing import List, Optional
from collections import deque

from process import CS_PID, Process, Schedule, Segment


def mlfq(processes: List[Process], quanta: Optional[List[int]] = None,
         boost_interval: Optional[int] = None) -> Schedule:
    """Multi-Level Feedback Queue.

    Processes enter the top queue. Queue 0 has the highest priority and uses
    the first configured quantum. Processes that consume a full quantum move
    to the next queue; the final queue is FCFS. A process that completes or is
    preempted by a higher-priority queue does not leave behind an extra quantum.

    Arrivals are inserted into the top queue, and equal-priority processes run
    in FIFO order. The optional boost moves every unfinished process to queue 0.
    """
    if not processes:
        return []

    quanta = quanta or [2, 4, 8]
    if any(q <= 0 for q in quanta):
        raise ValueError("All MLFQ quanta must be positive")
    if boost_interval is not None and boost_interval <= 0:
        raise ValueError("boost_interval must be positive")

    remaining = {p.pid: p.burst for p in processes}
    levels = [deque() for _ in quanta]
    used_quantum = {p.pid: 0 for p in processes}
    arrivals = sorted(processes, key=lambda p: (p.arrival, p.pid))
    next_arrival = 0
    time = 0
    schedule: Schedule = []

    # Jump directly to the first arrival if the CPU starts idle.
    if arrivals:
        time = arrivals[0].arrival

    while any(r > 0 for r in remaining.values()):
        if boost_interval is not None and time > 0 and time % boost_interval == 0:
            waiting = set()
            for level in levels:
                waiting.update(level)
                level.clear()
            for pid, left in remaining.items():
                if left > 0:
                    waiting.add(pid)
            for pid in sorted(waiting, key=lambda pid: (next(p.arrival for p in arrivals if p.pid == pid), pid)):
                levels[0].append(pid)
                used_quantum[pid] = 0

        while next_arrival < len(arrivals) and arrivals[next_arrival].arrival <= time:
            p = arrivals[next_arrival]
            if remaining[p.pid] > 0:
                levels[0].append(p.pid)
                used_quantum[p.pid] = 0
            next_arrival += 1

        pid = None
        level = None
        for i, queue in enumerate(levels):
            if queue:
                pid = queue.popleft()
                level = i
                break

        if pid is None:
            if next_arrival >= len(arrivals):
                break
            time = max(time, arrivals[next_arrival].arrival)
            continue

        start = time
        time += 1
        remaining[pid] -= 1

        if schedule and schedule[-1].pid == pid and schedule[-1].end == start:
            schedule[-1] = Segment(pid, schedule[-1].start, time)
        else:
            schedule.append(Segment(pid, start, time))

        if remaining[pid] > 0:
            used_quantum[pid] += 1

            while next_arrival < len(arrivals) and arrivals[next_arrival].arrival <= time:
                p = arrivals[next_arrival]
                if remaining[p.pid] > 0:
                    levels[0].append(p.pid)
                    used_quantum[p.pid] = 0
                next_arrival += 1

            quantum = quanta[level]
            if used_quantum[pid] >= quantum:
                level = min(level + 1, len(levels) - 1)
                used_quantum[pid] = 0

            levels[level].append(pid)
        else:
            used_quantum[pid] = 0

    return schedule


def with_context_switch_cost(schedule: Schedule, cost: int) -> Schedule:
    """Insert context-switch overhead between segments of different processes.

    Existing segment times are shifted after every inserted overhead segment.
    A zero or negative cost is a no-op.
    """
    if cost <= 0:
        return list(schedule)

    result: Schedule = []
    offset = 0

    for segment in schedule:
        if result and segment.pid != result[-1].pid:
            cs_start = result[-1].end
            cs_end = cs_start + cost
            result.append(Segment(CS_PID, cs_start, cs_end))
            offset += cost

        shifted_start = segment.start + offset
        shifted_end = segment.end + offset
        result.append(Segment(segment.pid, shifted_start, shifted_end))

    return result
