from collections.abc import Callable, Iterable, Sequence
from typing import TypeVar

T = TypeVar("T")


def legacy_first(items: Iterable[T], accept: Callable[[T], bool]) -> T | None:
    for item in items:
        if accept(item):
            return item
    return None


def first_match[T](items: Iterable[T], accept: Callable[[T], bool]) -> T | None:
    for item in items:
        if accept(item):
            return item
    return None


def require_last[T](entries: Sequence[T]) -> T:
    if not entries:
        raise LookupError("Dziennik jest pusty")
    return entries[-1]


def added_entry[T](entries: Sequence[T], entry: T) -> tuple[T, ...]:
    return (*entries, entry)
