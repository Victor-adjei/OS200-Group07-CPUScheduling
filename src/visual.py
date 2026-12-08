"""Visual display (Gantt charts). Text-only output caps this criterion at half marks.

Owner: Member C (shared work)
"""
from process import Schedule


def show_gantt(name: str, schedule: Schedule) -> None:
    """TODO: matplotlib broken_barh chart, one row per pid, a distinct colour for
    CS_PID overhead, time on the x axis. Also offer a bar chart comparing averages."""
    raise NotImplementedError
