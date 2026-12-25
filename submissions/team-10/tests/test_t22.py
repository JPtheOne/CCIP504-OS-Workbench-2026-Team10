"""T22 stub. Responsibility: verify the pass condition for T22 only."""


def test_t22():
    """Experiment: CPU vs file I/O

    Required evidence: Use 12 jobs, 1 and 4 workers, three trials each. Compare
    10,000 locked increments per job with 12 cycles of writing, syncing and reading
    back 4 KiB per job. Report elapsed and process CPU time.
    """
    raise NotImplementedError
