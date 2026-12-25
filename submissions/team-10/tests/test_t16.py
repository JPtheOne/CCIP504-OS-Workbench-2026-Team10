"""T16 stub. Responsibility: verify the pass condition for T16 only."""


def test_t16():
    """Action: Set a budget of 4 logical units. Hold a 3-unit job. Submit a 2-unit job
    and a 5-unit job. Release the first job.

    Pass condition: The 2-unit job waits, then runs. Reject the 5-unit request as
    impossible. Usage stays between 0 and 4 and returns to 0.
    """
    raise NotImplementedError
