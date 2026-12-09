from collections.abc import Callable, Iterable, Sequence
from typing import Generic, TypeVar

from generic_selection import require_last

T = TypeVar("T")


class LegacyJournal(Generic[T]):
    def __init__(self, source: Iterable[T] = ()) -> None:
        self._entries = list(source)

    def append(self, value: T) -> None:
        self._entries.append(value)

    def snapshot(self) -> tuple[T, ...]:
        return tuple(self._entries)

    def latest(self) -> T | None:
        if not self._entries:
            return None
        return self._entries[-1]

    def require_latest(self) -> T:
        return require_last(self._entries)

    def project[R](self, convert: Callable[[T], R]) -> tuple[R, ...]:
        return tuple(convert(value) for value in self._entries)


class Journal[T = int](LegacyJournal[T]):
    pass


def count_entries(entries: Sequence[object]) -> int:
    return len(entries)
