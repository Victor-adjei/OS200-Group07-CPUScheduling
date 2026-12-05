"""Runs algorithms on the same input and prints one comparison table.

Owner: Member B (shared work)
"""
from typing import Callable, Dict, List

from metrics import compute_metrics
from process import Process


def run_all(processes: List[Process], algorithms: Dict[str, Callable]) -> Dict[str, Dict]:
    """algorithms maps a display name to a zero-argument callable returning a Schedule.
    Returns {name: {"schedule": ..., "metrics": ...}}. Algorithms that raise
    NotImplementedError are skipped so the group can integrate gradually."""
    results = {}
    for name, fn in algorithms.items():
        try:
            schedule = fn()
        except NotImplementedError:
            continue
        results[name] = {"schedule": schedule, "metrics": compute_metrics(processes, schedule)}
    return results


def print_table(results: Dict[str, Dict]) -> None:
    """TODO: print a neat table: Algorithm | Avg Wait | Avg Turnaround | Avg Response
    | CPU Util | Context Switches. Mark the best value in each column."""
    raise NotImplementedError
