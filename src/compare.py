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
    """Print scheduling metrics and mark the best value in each column."""
    columns = [
        ("Algorithm", None, None),
        ("Avg Wait", "avg_waiting", min),
        ("Avg Turnaround", "avg_turnaround", min),
        ("Avg Response", "avg_response", min),
        ("CPU Util", "cpu_utilization", max),
        ("Context Switches", "context_switches", min),
    ]

    widths = [
        max(len(header), *(len(name) for name in results))
        if index == 0
        else max(len(header), 10 if metric != "context_switches" else 16)
        for index, (header, metric, _) in enumerate(columns)
    ]
    header = " | ".join(
        title.ljust(widths[index]) for index, (title, _, _) in enumerate(columns)
    )
    separator = "-+-".join("-" * width for width in widths)
    print(header)
    print(separator)

    if not results:
        return

    best = {
        metric: operation(
            result["metrics"][metric] for result in results.values()
        )
        for _, metric, operation in columns
        if metric is not None
    }

    for name, result in results.items():
        metrics = result["metrics"]
        values = [name]
        for _, metric, _ in columns[1:]:
            value = metrics[metric]
            formatted = (
                f"{value:.1%}" if metric == "cpu_utilization"
                else f"{value:.2f}" if metric != "context_switches"
                else str(value)
            )
            if value == best[metric]:
                formatted += "*"
            values.append(formatted)
        print(" | ".join(
            value.ljust(widths[index])
            for index, value in enumerate(values)
        ))
    print("* Best value in each metric column")
