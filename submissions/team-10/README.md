# OS Workbench: Team 10

## Project

Concurrent job processing platform for CCIP504. Jobs enter a bounded queue, run on
a pool of worker threads and end with a result or an error.

Status: interface stubs only. No behavior is implemented yet.

## Team

Team code: team-10. Module owners are listed by role.

| Role | Modules |
| --- | --- |
| NUCLEO | `src/jobs_model.py`, `src/scheduler.py`, `src/eventlog.py` (interface) |
| RECURSOS | `src/resources.py`, `src/eventlog.py` (persistence), `src/jobs.py` (wait, counter, file) |
| PROCESOS | `src/server.py`, `src/jobs.py` (child, fail), `helper/child_sum.py` |
| Observability | `src/testcenter.py` (TODO: assign to a team member) |

## Start

Requires Python 3.10 or later. The application uses the standard library only.

TODO: exact start command.

## Test

Run from `submissions/team-10/`. pytest is a development tool only.

```
python -m venv .venv
# Activate .venv, then:
python -m pip install pytest
python -m pytest tests
```

All tests fail with `NotImplementedError` until the modules are implemented.

## Reset

TODO: exact command to clear counters, result files and logs.

## Stop

TODO: exact graceful stop command.

## Layout

| Path | Content |
| --- | --- |
| `src/` | Application modules |
| `helper/` | Child process program |
| `tests/` | One file per test ID (T01-T25) and an E26 placeholder |
| `bench/` | T17 benchmark script and results |
| `docs/` | Job schema and architecture |
| `evidence/` | TODO: sanitized test exports |
