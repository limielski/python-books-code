from collections.abc import Callable, Generator, Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Reading:
    value: int


def inspect_log(
    records: Iterable[Reading],
) -> Generator[Reading, None, int]:
    count = 0
    for record in records:
        count += 1
        yield record
    return count


def inspect_all(
    sources: Iterable[Callable[[], Generator[Reading, None, int]]],
) -> Generator[Reading, None, int]:
    total = 0
    for open_source in sources:
        total += yield from open_source()
    return total


def calibrator() -> Generator[int, int | None, int]:
    offset = 0
    while True:
        try:
            adjustment = yield offset
        except ValueError:
            offset = 0
        except GeneratorExit:
            return offset
        else:
            if adjustment is not None:
                offset += adjustment
