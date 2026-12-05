"""Reads process lists from CSV or JSON.

Owner: Member A (shared work)

CSV columns: pid,arrival,burst,priority   (priority optional, defaults to 0)
JSON: a list of objects with the same keys.
"""
import csv
import json
from typing import List

from process import Process


def load_processes(path: str) -> List[Process]:
    if path.lower().endswith(".json"):
        with open(path, newline="") as f:
            rows = json.load(f)
    else:
        with open(path, newline="") as f:
            rows = list(csv.DictReader(f))
    procs = [
        Process(
            pid=str(r["pid"]).strip(),
            arrival=int(r["arrival"]),
            burst=int(r["burst"]),
            priority=int(r.get("priority", 0) or 0),
        )
        for r in rows
    ]
    for p in procs:
        if p.burst <= 0 or p.arrival < 0:
            raise ValueError(f"Invalid process {p}: burst must be > 0 and arrival >= 0")
    return procs
