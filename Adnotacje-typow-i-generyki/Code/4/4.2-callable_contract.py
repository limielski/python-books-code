from collections.abc import Callable

def quote(pages: int, rule: Callable[[int], int]) -> int:
    return rule(pages)
