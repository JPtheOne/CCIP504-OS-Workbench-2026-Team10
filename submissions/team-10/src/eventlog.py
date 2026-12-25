"""Append-only event log.

Owner: NUCLEO (interface), RECURSOS (persistence).
Responsibility: write one JSON line per event, with a monotonic sequence number
and a monotonic timestamp, and read the events back.
Tests served: T01-T25 (trace evidence), in particular T07, T09, T10, T13 and T18.
"""

from __future__ import annotations


class EventLog:
    def __init__(self, path: str):
        raise NotImplementedError

    def append(self, event: str, **fields) -> None:
        """Write one JSON line with monotonic seq and monotonic timestamp."""
        raise NotImplementedError

    def read_all(self) -> list[dict]:
        """Return every event in the order it was written."""
        raise NotImplementedError

    def close(self) -> None:
        """Flush and close the file."""
        raise NotImplementedError
