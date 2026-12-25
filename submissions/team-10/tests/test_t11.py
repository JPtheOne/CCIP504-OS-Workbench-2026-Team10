"""T11 stub. Responsibility: verify the pass condition for T11 only."""


def test_t11():
    """Action: Run 10 CPU jobs. Each increments the same shared counter 10,000 times.
    Repeat the run three times.

    Pass condition: Start at zero each time. The final value is 100,000 in all three
    runs. Identify the atomic operation or lock protecting the update.
    """
    raise NotImplementedError
