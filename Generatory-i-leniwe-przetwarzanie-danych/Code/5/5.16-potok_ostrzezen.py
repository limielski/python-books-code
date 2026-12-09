from collections.abc import Callable, Iterable, Iterator
from itertools import islice


def warning_stream[T](
    source: Iterable[T],
    keep: Callable[[T], bool],
    render: Callable[[T], str],
) -> Iterator[str]:
    selected = (record for record in source if keep(record))
    return map(render, selected)


def eager_warnings[T](
    source: Iterable[T],
    keep: Callable[[T], bool],
    render: Callable[[T], str],
) -> list[str]:
    selected = [record for record in source if keep(record)]
    return [render(record) for record in selected]


def first_warnings[T](
    source: Iterable[T],
    keep: Callable[[T], bool],
    render: Callable[[T], str],
    limit: int,
) -> list[str]:
    if type(limit) is not int:
        raise TypeError("limit musi być liczbą całkowitą")
    if limit < 0:
        raise ValueError("limit musi być nieujemny")
    if limit == 0:
        return []
    return list(islice(warning_stream(source, keep, render), limit))
