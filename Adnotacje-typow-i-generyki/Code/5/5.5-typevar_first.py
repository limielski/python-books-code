from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")

def first(values: Sequence[T]) -> T | None:
    if not values:
        return None
    return values[0]
