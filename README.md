# OS200-Group07-CPUScheduling

CPU scheduling simulator for Operating Systems (Valley View University, Fall 2026).

## Who built what
| Member | GitHub | Module |
|---|---|---|
| Yeboah Victor Adjei | @Victor-adjei | Module 1: FCFS, SJF / SRTF |
| Tetteh Obenewaah Dede Faustina | @Faustina-Obenewah | Module 2: Round Robin, Priority with aging |
| Elijah Nii Nortey Dowuona | @assurance05op | Module 3: MLFQ, context-switch cost |

Shared work: loader.py (A), metrics.py and compare.py (B), visual.py and this README (C), main.py (all).

## Install
    python -m pip install matplotlib pytest

## Run
    python src/main.py --input data/basic.csv --quantum 4

## Test
    python -m pytest tests/

## Input format
CSV with columns `pid,arrival,burst,priority` (lower priority number = higher priority). JSON with the same keys also works.

## Design decisions
- FCFS: processes are sorted by arrival; equal arrivals keep their input order. If the CPU is idle, the clock jumps to the next arrival, so idle time appears as a gap in the schedule.
- SJF (non-preemptive): picks the smallest burst among arrived processes; ties go to the earlier arrival, then input order.
- SRTF (preemptive): picks the smallest remaining time among arrived processes; a tie never interrupts the running process (the earlier arrival wins). Consecutive slices of the same process are merged into one segment.
<<<<<<< HEAD
- Round Robin: where a newly arrived process is queued relative to a preempted one:
- Aging rule:
- MLFQ rules (queues, quanta, promotion/demotion, boost):
git add README.md
git commit -m "merge main into module1-fcfs-sjf"
python -m pytest tests/
git push
=======
- Priority ties: earlier arrival time, then PID order. Lower numeric priority is higher priority.
- Round Robin: arrivals during a time slice are enqueued in arrival/PID order before the preempted process is put at the back of the ready queue.
- Priority aging: each waiting process improves by one priority level after every configured aging interval; its priority is floored at 0. Its waiting counter resets after each improvement.
- MLFQ rules (queues, quanta, promotion/demotion, boost): to be documented by the Module 3 owner.

>>>>>>> 9b6001c6c7f64c36072fb97ebd1babacfb936c53
## Test data
- `basic.csv`: mixed arrivals
- `same_arrival.csv`: all arrive at time 0
- `edge_case.csv`: idle gap at start, convoy effect (long job first), tie in priority, late arrival after idle
- `preemption_chain.csv`: each new arrival preempts the running process (SRTF preempts repeatedly)
- `sample.json`: the `basic.csv` processes in JSON format