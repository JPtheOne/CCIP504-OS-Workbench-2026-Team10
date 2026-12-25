"""Job types, handlers and parameter validation.

Owner: RECURSOS (wait, counter, file), PROCESOS (child, fail).
Responsibility: validate parameters before a job enters the queue, and run the
handler registered for each job type.
Tests served: T01-T10 and T17 (wait), T11, T22 and T25 (counter), T12 and T22
(file), T13, T16 and T23 (shared resources), T14, T15 and T24 (child, fail).

Handler signature for every job type: run(job: Job, ctx: JobContext) -> object
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from .eventlog import EventLog
from .jobs_model import Job
from .resources import OrderedLocks, UnitBudget
from .scheduler import ValidationError  # noqa: F401  (raised by validate)

WAIT = "wait"
COUNTER = "counter"
FILE = "file"
CHILD = "child"
FAIL = "fail"


@dataclass
class JobContext:
    """Shared state passed to every handler."""

    counter: object  # TODO: agree on the shared counter type and its lock
    data_dir: str
    budget: UnitBudget
    locks: OrderedLocks
    log: EventLog


def run_wait(job: Job, ctx: JobContext) -> object:
    """Wait for params["ms"] milliseconds."""
    raise NotImplementedError


def run_counter(job: Job, ctx: JobContext) -> object:
    """Increment the shared counter params["increments"] times."""
    raise NotImplementedError


def run_file(job: Job, ctx: JobContext) -> object:
    """Append one JSON line with the job ID and params["text"]."""
    raise NotImplementedError


def run_child(job: Job, ctx: JobContext) -> object:
    """Send params["a"] and params["b"] to helper/child_sum.py; return the sum."""
    raise NotImplementedError


def run_fail(job: Job, ctx: JobContext) -> object:
    """Fail on purpose. Takes no parameters."""
    raise NotImplementedError


REGISTRY: dict[str, Callable[[Job, JobContext], object]] = {
    WAIT: run_wait,
    COUNTER: run_counter,
    FILE: run_file,
    CHILD: run_child,
    FAIL: run_fail,
}


def validate(type: str, params: dict) -> None:
    """Raise ValidationError for an unknown type or bad parameters.

    A negative wait, such as W(-1) in T02, must be rejected here.
    """
    raise NotImplementedError
