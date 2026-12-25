# Job schema

The code definition is in `src/jobs_model.py`.

## States

| State | Meaning |
| --- | --- |
| QUEUED | Accepted and waiting for a worker |
| RUNNING | Executing on a worker thread |
| COMPLETED | Finished with a result |
| FAILED | Finished with an error |

Transitions: QUEUED -> RUNNING -> COMPLETED or FAILED. Refused submissions are not
jobs. They are stored separately as `Rejection` records.

## Job fields

| Field | Type | Notes |
| --- | --- | --- |
| id | str | Unique |
| type | str | wait, counter, file, child or fail |
| params | dict | See Job types |
| priority | int | Default 0. Lower numbers run first |
| seq | int | Arrival order; breaks priority ties |
| client_tag | str or None | Set by the client |
| state | JobState | See States |
| worker_id | int or None | None until dispatched |
| submitted_at | float | Set on acceptance |
| started_at | float or None | None until dispatched |
| finished_at | float or None | None until finished |
| result | object or None | Set when completed |
| error | str or None | Set when failed |

## Rejection fields

| Field | Type |
| --- | --- |
| reason | str |
| submitted_at | float |
| client_tag | str or None |

## Job types

| Type | Params |
| --- | --- |
| wait | ms |
| counter | increments |
| file | text |
| child | a, b |
| fail | none |

## Defaults

| Setting | Default |
| --- | --- |
| Workers | 1 |
| Waiting slots | 20 (running jobs do not count) |
| Policy | FCFS (`"fcfs"`) |

## Open questions

Decide these as a team before implementing module logic.

1. T13, T16 and T23 need jobs that request locks or budget units, but no job type
   has parameters for them. Proposal: optional `units` and `locks` on `wait`.
2. How does a job activate `FAIL_MODE=1` in the child helper for T15 and T24, given
   that `child` only accepts `a` and `b`?
3. T22 needs file jobs that run 12 cycles of writing, syncing and reading back
   4 KiB. The `file` type only appends one line.
4. How does a test hold one running job (T06, T10, T16, T18)? `pause_dispatch` only
   stops new dispatches.
5. What is the type of the shared counter, and where does its lock live?
6. How does `UnitBudget.acquire` signal an impossible request?
7. `Server` and `Scheduler` have no parameter for their collaborators
   (scheduler and Test Center for `Server`, `JobContext` for `Scheduler`).
8. What does `submit` raise after a graceful stop is requested (T18)?
