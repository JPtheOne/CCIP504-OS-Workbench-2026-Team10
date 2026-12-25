# OS Workbench: Team 10

## Project

Concurrent job processing platform for CCIP504. Jobs enter a bounded queue, run on
a pool of worker threads and end with a result or an error.

Status: interface stubs only. No behavior is implemented yet.

## Team

Team code: team-10. Four members, one role each. Members are not named here because
this repository is public.

| Role | Modules | Tests |
| --- | --- | --- |
| NUCLEO | `src/jobs_model.py`, `src/scheduler.py`, `src/eventlog.py` (interface) | T01-T10, T18 |
| RECURSOS | `src/resources.py`, `src/eventlog.py` (persistence), `src/jobs.py` (wait, counter, file) | T11-T13, T16, T19, T20, T23 |
| PROCESOS | `src/server.py` and browser interface, `src/jobs.py` (child, fail), `helper/child_sum.py` | T14, T15, T24 |
| OBSERVABILIDAD | `src/testcenter.py`, `bench/`, result exports in `evidence/` | T17, T21, T22, T25 |

Each member also chooses a different E26 experiment from T19-T25.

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
