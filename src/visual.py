"""Visual display (Gantt charts).

Owner: Member C (shared work)
"""
from typing import Optional, Sequence

from process import CS_PID, Schedule


def show_gantt(name: str, schedule: Schedule,
               averages: Optional[Sequence[float]] = None) -> None:
    """Show a text and matplotlib Gantt chart for a CPU schedule.

    One row is used for each process. Context-switch overhead is shown separately
    in red. If matplotlib is not installed, the function falls back to a text
    representation instead of raising an import error.
    """
    if not schedule:
        print(f"{name}: no scheduled segments")
        return

    # A compact text Gantt chart is useful in terminals and when matplotlib is
    # unavailable.
    print(f"\n{name}:")
    print(" | ".join(f"{s.pid}[{s.start}-{s.end}]" for s in schedule))

    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Install matplotlib with 'python -m pip install matplotlib' for a graphical chart.")
        return

    pids = list(dict.fromkeys(s.pid for s in schedule))
    pids = [pid for pid in pids if pid != CS_PID] + ([CS_PID] if CS_PID in pids else [])
    y_positions = {pid: i for i, pid in enumerate(pids)}

    fig, ax = plt.subplots(figsize=(10, max(3, len(pids) * 0.65)))
    colors = plt.cm.tab20

    for segment in schedule:
        if segment.pid == CS_PID:
            color = "crimson"
        else:
            pid_index = pids.index(segment.pid)
            color = colors(pid_index % 20)
        ax.broken_barh(
            [(segment.start, segment.end - segment.start)],
            (y_positions[segment.pid] - 0.35, 0.7),
            facecolors=color,
        )

    ax.set_yticks(range(len(pids)), pids)
    ax.set_xlabel("Time")
    ax.set_ylabel("Process")
    ax.set_title(f"Gantt Chart - {name}")
    ax.grid(axis="x", alpha=0.3)
    plt.tight_layout()

    if averages:
        labels = ["Avg Wait", "Avg Turnaround", "Avg Response"]
        values = list(averages[:3])
        fig2, ax2 = plt.subplots()
        ax2.bar(labels, values)
        ax2.set_title(f"Average Metrics - {name}")
        fig2.tight_layout()

    plt.show()
