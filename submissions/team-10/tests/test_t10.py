"""T10 stub. Responsibility: verify the pass condition for T10 only."""


def test_t10():
    """Action: Use priority mode. Hold A at priority 3. Queue B, C, D at priorities 2,
    1, 1. Release A.

    Pass condition: A finishes first. Dispatch C, D, B in that order. C precedes D
    because it arrived earlier.
    """
    raise NotImplementedError
