from collections.abc import Callable, Iterable, Iterator

type Report = tuple[int, int | None]


def twice(source: Iterable[int]) -> Report:
    count = sum(1 for _ in source)
    first = next(iter(source), None)
    return count, first


def materialized(source: Iterable[int]) -> Report:
    return twice(list(source))


def from_factory(new_source: Callable[[], Iterator[int]]) -> Report:
    count = sum(1 for _ in new_source())
    first = next(new_source(), None)
    return count, first


def single_pass(source: Iterable[int]) -> Report:
    cursor = iter(source)
    first = next(cursor, None)
    if first is None:
        return 0, None
    return 1 + sum(1 for _ in cursor), first
