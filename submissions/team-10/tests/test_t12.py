"""T12 stub. Responsibility: verify the pass condition for T12 only."""


def test_t12():
    """Action: Submit 30 file jobs. Each appends one JSON line containing its ID and
    the text “OK” to the same file.

    Pass condition: Parse the file after completion. Exactly 30 valid records match
    the accepted IDs, with no missing, duplicated or mixed lines.
    """
    raise NotImplementedError
