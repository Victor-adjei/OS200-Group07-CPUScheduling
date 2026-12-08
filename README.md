# OS200-GroupNN-CPUScheduling

CPU scheduling simulator for Operating Systems (Valley View University, Fall 2026).

## Who built what
| Member | GitHub | Module |
|---|---|---|
| (Member A full name) | @username | Module 1: FCFS, SJF / SRTF |
| (Member B full name) | @username | Module 2: Round Robin, Priority with aging |
| (Member C full name) | @username | Module 3: MLFQ, context-switch cost |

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
- Tie-breaking rule (SJF/SRTF, Priority): shortest remaining time first (SRTF) preempts shorter jobs, and ties are broken by higher priority (lower number)
- Round Robin: where a newly arrived process is queued relative to a preempted one: newly arrived processes are added to the end of the ready queue, after the currently running process
- Aging rule: priority is increased (numerically decreased) by 1 for every 5 time units a process spends waiting in the ready queue
- MLFQ rules (queues, quanta, promotion/demotion, boost): 3 queues by default with quanta 2, 4, and 8 units; all arrivals enter queue 0, FIFO processes are selected within a level, using a full quantum demotes to the next level, the lowest queue is FCFS, and an optional periodic boost returns unfinished processes to queue 0.

## Test data
- `basic.csv`: mixed arrivals
- `same_arrival.csv`: all arrive at time 0
- `edge_case.csv`: idle gap at start, convoy effect (long job first), tie in priority, late arrival after idle
