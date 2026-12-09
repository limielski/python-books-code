from collections.abc import Sequence
from typing import Any

def first_any(values: Sequence[Any]) -> Any:
    if not values:
        return None
    return values[0]
