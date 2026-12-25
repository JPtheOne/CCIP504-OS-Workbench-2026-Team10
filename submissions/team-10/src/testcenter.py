"""Test Center: run published cases and export observed results.

Owner: observability role.
Responsibility: register test functions, run them separately or in sequence, and
export the results as CSV and JSON.
Tests served: T01-T25 (runner and export).

Each result dict has the keys: test_id, settings, input, expected, observed,
passed, trace_ref.
"""

from __future__ import annotations

from typing import Callable


class TestCenter:
    __test__ = False  # Not a pytest test class, despite its name.

    def register(self, test_id: str, fn: Callable) -> None:
        raise NotImplementedError

    def run(self, ids: list[str] | None = None) -> list[dict]:
        """Run the given IDs in order, or every registered test if None."""
        raise NotImplementedError

    def export_csv(self, path: str):
        raise NotImplementedError

    def export_json(self, path: str):
        raise NotImplementedError
