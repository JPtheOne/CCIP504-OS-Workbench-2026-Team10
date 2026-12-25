"""T13 stub. Responsibility: verify the pass condition for T13 only."""


def test_t13():
    """Action: Launch two jobs together. One requests resources A then B, the other B
    then A. Hold both for 50 ms. Repeat 10 times.

    Pass condition: Always acquire locks in the same global order. Log acquisition
    and release. Both jobs finish in every round within 5 seconds per round.
    """
    raise NotImplementedError
