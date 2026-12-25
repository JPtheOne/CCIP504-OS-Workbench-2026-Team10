"""T23 stub. Responsibility: verify the pass condition for T23 only."""


def test_t23():
    """Experiment: Memory budget

    Required evidence: Hold 6 MiB of an 8 MiB simulated budget. A 4 MiB job waits
    and a 9 MiB request is rejected. Release the first job. The waiting job
    completes and usage returns to zero.
    """
    raise NotImplementedError
