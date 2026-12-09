from collections.abc import Iterable, Iterator


def numbered[T](source: Iterable[T]) -> Iterator[tuple[int, T]]:
    for position, item in enumerate(source, 1):
        yield (position, item)
