from collections.abc import Callable, Iterable, Iterator
from itertools import chain, islice, repeat

type Log = tuple[int, ...]


def record_calibration(probe: Callable[[], Log]) -> Log:
    return probe()


def render_all[T](source: Iterable[T], render: Callable[[T], str]) -> list[str]:
    return [render(item) for item in source]


def render_lazily[T](
    source: Iterable[T], render: Callable[[T], str]
) -> Iterator[str]:
    return map(render, source)


def replay(log: Log, copies: int) -> Iterator[int]:
    return chain.from_iterable(repeat(log, copies))


def prefix[T](source: Iterable[T], limit: int) -> list[T]:
    if type(limit) is not int:
        raise TypeError("limit musi być liczbą całkowitą")
    if limit < 0:
        raise ValueError("limit musi być nieujemny")
    return list(islice(source, limit))
