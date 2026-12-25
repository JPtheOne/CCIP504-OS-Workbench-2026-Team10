"""Child process program for "child" jobs.

Owner: PROCESOS.
Responsibility: read two integers from stdin, write their sum to stdout and exit
with code 0. Exit with code 2 when the environment variable FAIL_MODE=1 is set.
Tests served: T14, T15, T24.
"""


def main() -> int:
    """Return the process exit code."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
