"""Logical resource budget and ordered locks.

Owner: RECURSOS.
Responsibility: limit logical units in use, and acquire named locks in one global
order so that circular wait cannot occur.
Tests served: T13, T15, T16, T20, T23, T24.
"""

from __future__ import annotations

from typing import ContextManager

from .eventlog import EventLog


class UnitBudget:
    def __init__(self, total: int):
        raise NotImplementedError

    def acquire(self, units: int, timeout: float | None = None) -> bool:
        """Wait for units. Return False on timeout.

        A request with units > total is impossible and must be rejected.
        TODO: agree on how the rejection is signaled (exception type).
        """
        raise NotImplementedError

    def release(self, units: int) -> None:
        raise NotImplementedError

    def usage(self) -> int:
        """Return the units in use, always between 0 and total."""
        raise NotImplementedError


class OrderedLocks:
    def __init__(self, names: list[str], log: EventLog | None = None):
        raise NotImplementedError

    def hold(self, names: list[str]) -> ContextManager:
        """Hold the named locks, always acquired in sorted order.

        Logs each acquisition and release.
        """
        raise NotImplementedError
