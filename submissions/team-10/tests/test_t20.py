"""T20 stub. Responsibility: verify the pass condition for T20 only."""


def test_t20():
    """Experiment: Deadlock

    Required evidence: Request A and B in opposite orders. Synchronize after the
    first lock, then use a 200 ms timeout on the second to break circular wait. Show
    both jobs finishing under a common lock order.
    """
    raise NotImplementedError
