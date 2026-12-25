"""T19 stub. Responsibility: verify the pass condition for T19 only."""


def test_t19():
    """Experiment: Race condition

    Required evidence: Two threads increment a counter 100 times each. Use barriers
    to force both to read the same old value in the unlocked run. Show lost updates.
    Repeat with a lock and obtain 200.
    """
    raise NotImplementedError
