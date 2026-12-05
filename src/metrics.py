"""Computes metrics from ANY schedule, so every algorithm is measured the same way.

Owner: Member B (shared work)

Definitions (use these exact words in the report):
  completion  = end time of the process's last segment
  turnaround  = completion - arrival
  waiting     = turnaround - burst
  response    = first start - arrival
"""
from typing import Dict, List

from process import CS_PID, Process, Schedule


def compute_metrics(processes: List[Process], schedule: Schedule) -> Dict:
    per_process = {}
    for p in processes:
        segs = [s for s in schedule if s.pid == p.pid]
        if not segs:
            raise ValueError(f"Process {p.pid} never ran")
        completion = max(s.end for s in segs)
        first_start = min(s.start for s in segs)
        turnaround = completion - p.arrival
        per_process[p.pid] = {
            "completion": completion,
            "turnaround": turnaround,
            "waiting": turnaround - p.burst,
            "response": first_start - p.arrival,
        }

    n = len(processes)
    end_time = max(s.end for s in schedule)
    busy = sum(s.end - s.start for s in schedule if s.pid != CS_PID)
    real = [s for s in schedule if s.pid != CS_PID]
    context_switches = sum(1 for a, b in zip(real, real[1:]) if a.pid != b.pid)

    return {
        "per_process": per_process,
        "avg_waiting": sum(m["waiting"] for m in per_process.values()) / n,
        "avg_turnaround": sum(m["turnaround"] for m in per_process.values()) / n,
        "avg_response": sum(m["response"] for m in per_process.values()) / n,
        "cpu_utilization": busy / end_time if end_time else 0.0,
        "context_switches": context_switches,
        "total_time": end_time,
    }
