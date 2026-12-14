"""Entry point.   Example:  python src/main.py --input data/basic.csv --quantum 4

Owner: all (shared work) - split: A = argument parsing, B = comparison call, C = charts.
"""
import argparse

from compare import print_table, run_all
from loader import load_processes
from module1_fcfs_sjf import fcfs, sjf, srtf
from module2_rr_priority import priority, round_robin
from module3_mlfq import mlfq, with_context_switch_cost  # noqa: F401  (use for the CS-cost run)
from visual import show_gantt


def main():
    ap = argparse.ArgumentParser(description="CPU scheduling simulator")
    ap.add_argument("--input", required=True, help="CSV or JSON process list")
    ap.add_argument("--quantum", type=int, default=4, help="Round Robin time quantum")
    ap.add_argument("--cs-cost", type=int, default=0, help="Context-switch cost")
    args = ap.parse_args()

    procs = load_processes(args.input)
    algorithms = {
        "FCFS": lambda: fcfs(procs),
        "SJF": lambda: sjf(procs),
        "SRTF": lambda: srtf(procs),
        f"RR (q={args.quantum})": lambda: round_robin(procs, args.quantum),
        "Priority": lambda: priority(procs),
        "Priority+aging": lambda: priority(procs, aging_interval=5),
        "MLFQ": lambda: mlfq(procs),
    }
    results = run_all(procs, algorithms)
    if not results:
        print("No algorithms implemented yet.")
        return
    try:
        print_table(results)
    except NotImplementedError:
        print("Implemented so far:", ", ".join(results))
    for name, result in results.items():
        schedule = result["schedule"]
        if args.cs_cost > 0:
            schedule = with_context_switch_cost(schedule, args.cs_cost)
            name = f"{name} (CS cost={args.cs_cost})"
        metrics = result["metrics"]
        averages = (
            metrics["avg_waiting"],
            metrics["avg_turnaround"],
            metrics["avg_response"],
        )
        show_gantt(name, schedule, averages)


if __name__ == "__main__":
    main()
