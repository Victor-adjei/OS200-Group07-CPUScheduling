# OS200-GroupNN-CPUScheduling

CPU scheduling simulator for Operating Systems (Valley View University, Fall 2026).

## Who built what
| Member | GitHub | Email | Module |
|---|---|---|---|
| (Member A full name) | @username |  | Module 1: FCFS, SJF / SRTF |
| Tetteh Obenewaah Dede Faustina | @Faustina-Obenewah | faustinaobenewaah@gmail.com | Module 2: Round Robin, Priority with aging |
| (Member C full name) | @username |  | Module 3: MLFQ, context-switch cost |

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
- Priority ties: earlier arrival time, then PID order. Lower numeric priority is higher priority. SJF/SRTF tie-breaking: to be documented by the Module 1 owner.
- Round Robin: arrivals during a time slice are enqueued in arrival/PID order before the preempted process is put at the back of the ready queue.
- Priority aging: each waiting process improves by one priority level after every configured aging interval; its priority is floored at 0. Its waiting counter resets after each improvement.
- MLFQ rules (queues, quanta, promotion/demotion, boost): to be documented by the Module 3 owner.

## Test data
- `basic.csv`: mixed arrivals
- `same_arrival.csv`: all arrive at time 0
- `edge_case.csv`: idle gap at start, convoy effect (long job first), tie in priority, late arrival after idle
