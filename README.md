# OS200-GroupNN-CPUScheduling

CPU scheduling simulator for Operating Systems (Valley View University, Fall 2026).

## Who built what
| Member | GitHub | Module |
|---|---|---|
| (Yeboah Victor Adjei) | @Victor-adjei | Module 1: FCFS, SJF / SRTF |
| (Tetteh Obenewaah Dede Faustina) | @Faustina-Obenewah | Module 2: Round Robin, Priority with aging |
| (Elijah Nii Nortey Dowuona) | @assurance05op | Module 3: MLFQ, context-switch cost |

Shared work: loader.py (A), metrics.py and compare.py (B), visual.py and this README (C), main.py (all).

## Install
    python -m pip install matplotlib pytest

## Run
    python src/main.py --input data/basic.csv --quantum 4

## Test
    python -m pytest tests/

## Input format
CSV with columns `pid,arrival,burst,priority` (lower priority number = higher priority). JSON with the same keys also works.

## Design decisions (fill these in as you decide them)
- FCFS: processes are sorted by arrival; equal arrivals keep their input order. If the CPU is idle, the clock jumps to the next arrival, so idle time appears as a gap in the schedule.
- SJF (non-preemptive): picks the smallest burst among arrived processes; ties go to the earlier arrival, then input order.
- SRTF (preemptive): picks the smallest remaining time among arrived processes; a tie never interrupts the running process (the earlier arrival wins). Consecutive slices of the same process are merged into one segment.
- Round Robin: where a newly arrived process is queued relative to a preempted one:
- Aging rule:
- MLFQ rules (queues, quanta, promotion/demotion, boost):
git add README.md
git commit -m "merge main into module1-fcfs-sjf"
python -m pytest tests/
git push
## Test data
- `basic.csv`: mixed arrivals
- `same_arrival.csv`: all arrive at time 0
- `edge_case.csv`: idle gap at start, convoy effect (long job first), tie in priority, late arrival after idle
