from collections.abc import Sequence

def summarize(values: Sequence[int]) -> tuple[int, int]:
    return len(values), sum(values)

assert summarize([12, 8]) == (2, 20)
assert summarize((12, 8)) == (2, 20)
