"""Module 3: MLFQ and context-switch cost.

Owner: Member C  (put your real name here)
"""
from typing import List, Optional
from collections import deque

from process import CS_PID, Process, Schedule, Segment


def mlfq(processes: List[Process], quanta: Optional[List[int]] = None,
         boost_interval: Optional[int] = None) -> Schedule:
    """Multi-Level Feedback Queue.

    New processes enter the highest queue. A process continues until its queue
    quantum expires, it completes, or a newly arrived/higher-priority process
    preempts it. A same-level arrival does not preempt the running process.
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
    time = arrivals[0].arrival if arrivals else 0
    schedule: Schedule = []
    running_pid = None
    running_level = None

    while any(r > 0 for r in remaining.values()):
        if boost_interval is not None and time > 0 and time % boost_interval == 0:
            waiting = set()
            for queue in levels:
                waiting.update(queue)
                queue.clear()
            if running_pid is not None:
                waiting.add(running_pid)
                running_pid = None
                running_level = None
            for pid in sorted(waiting, key=lambda pid: (
                next(p.arrival for p in arrivals if p.pid == pid), pid
            )):
                if remaining[pid] > 0:
                    levels[0].append(pid)
                    used_quantum[pid] = 0

        while next_arrival < len(arrivals) and arrivals[next_arrival].arrival <= time:
            p = arrivals[next_arrival]
            if remaining[p.pid] > 0:
                levels[0].append(p.pid)
                used_quantum[p.pid] = 0
            next_arrival += 1

        # A process running in a lower queue is preempted only by a queue above it.
        if running_pid is not None:
            for i in range(running_level):
                if levels[i]:
                    levels[running_level].append(running_pid)
                    running_pid = None
                    running_level = None
                    break

        if running_pid is None:
            for i, queue in enumerate(levels):
                if queue:
                    running_pid = queue.popleft()
                    running_level = i
                    break

        if running_pid is None:
            if next_arrival >= len(arrivals):
                break
            time = max(time, arrivals[next_arrival].arrival)
            continue

        pid = running_pid
        level = running_level
        start = time
        time += 1
        remaining[pid] -= 1
        used_quantum[pid] += 1

        if schedule and schedule[-1].pid == pid and schedule[-1].end == start:
            schedule[-1] = Segment(pid, schedule[-1].start, time)
        else:
            schedule.append(Segment(pid, start, time))

        if remaining[pid] == 0:
            used_quantum[pid] = 0
            running_pid = None
            running_level = None
            continue

        if used_quantum[pid] >= quanta[level]:
            if level < len(levels) - 1:
                level += 1
            used_quantum[pid] = 0
            levels[level].append(pid)
            running_pid = None
            running_level = None

    return schedule


def with_context_switch_cost(schedule: Schedule, cost: int) -> Schedule:
    """Insert context-switch overhead between segments of different processes."""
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
