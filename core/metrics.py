def exact_match(expected, output):
    """Score an answer using literal equality."""
    return int(expected == output)
