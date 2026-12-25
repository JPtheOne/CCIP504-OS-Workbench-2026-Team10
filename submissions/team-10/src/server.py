"""Local HTTP server and browser interface.

Owner: PROCESOS.
Responsibility: expose scheduler state, live events, job submission and the Test
Center. Bind to 127.0.0.1 only.
Tests served: T01-T25 (live views and Test Center runs).

Routes:
    TODO GET  /api/state
    TODO GET  /api/events     (server-sent events)
    TODO POST /api/jobs
    TODO POST /api/tests/run
"""

from __future__ import annotations


class Server:
    def serve(self, host: str = "127.0.0.1", port: int = 8000) -> None:
        """Serve until stopped. Any host other than 127.0.0.1 must be refused."""
        raise NotImplementedError
