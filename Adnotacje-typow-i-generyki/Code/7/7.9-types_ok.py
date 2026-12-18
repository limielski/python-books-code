from collections.abc import Callable, Sequence
from typing import assert_type

from generic_selection import first_match
from measurement_callbacks import announced
from reading_journal import Journal
from sample_lookup import Sample, is_sample


def label(value: Sample | str) -> str:
    if is_sample(value):
        assert_type(value, Sample)
        return value.name
    assert_type(value, str)
    return value


def read(value: int, *, offset: int) -> int:
    return value + offset


def receive_text(value: object) -> str:
    return str(value)


sample = Sample("K-1", 42)
assert_type(first_match([sample], lambda item: item.value == 42), Sample | None)
counts = Journal()
counts.append(42)
assert_type(counts.require_latest(), int)
assert_type(counts.project(str), tuple[str, ...])
view: Sequence[object] = counts.snapshot()
formatter: Callable[[Sample], object] = receive_text
report = announced(read, lambda: None)
assert_type(report(40, offset=2), int)
