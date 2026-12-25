"""Bounded queue, dispatch policy and worker pool.

Owner: NUCLEO.
Responsibility: accept or reject submissions, dispatch jobs by policy ("fcfs" or
"priority", non-preemptive), run them on worker threads and stop without losing
accepted work. Capacity counts waiting jobs only. Idle workers must block.
Tests served: T01-T10, T17, T18, T21. All other job tests run through it.

Import note: src.jobs imports ValidationError from this module, so this module
must not import src.jobs at the top level.
"""

from __future__ import annotations

from .eventlog import EventLog
from .jobs_model import Job


class QueueFullError(Exception):
    """All waiting slots are in use."""


class ValidationError(Exception):
    """The job type or its parameters are invalid."""


class ConfigChangeError(Exception):
    """Settings cannot change while unfinished jobs exist."""


class Scheduler:
    def __init__(
        self,
        workers: int = 1,
        capacity: int = 20,
        policy: str = "fcfs",
        log: EventLog | None = None,
    ):
        raise NotImplementedError

    def submit(
        self,
        type: str,
        params: dict,
        priority: int = 0,
        client_tag: str | None = None,
    ) -> Job:
        """Queue a job. Raises QueueFullError or ValidationError."""
        raise NotImplementedError

    def start(self) -> None:
        """Start the worker threads."""
        raise NotImplementedError

    def pause_dispatch(self) -> None:
        """Test gate: keep accepting jobs, but do not dispatch them."""
        raise NotImplementedError

    def resume_dispatch(self) -> None:
        """Release the test gate."""
        raise NotImplementedError

    def graceful_stop(self) -> None:
        """Reject new jobs, drain accepted jobs, join workers and close files."""
        raise NotImplementedError

    def wait_idle(self, timeout: float | None = None) -> bool:
        """Block until no unfinished jobs remain. Return False on timeout."""
        raise NotImplementedError

    def snapshot(self) -> dict:
        """Return the keys queued, running, completed, failed and rejections."""
        raise NotImplementedError

    def set_config(self, workers: int, capacity: int, policy: str) -> None:
        """Change settings. Raises ConfigChangeError if unfinished jobs exist."""
        raise NotImplementedError
