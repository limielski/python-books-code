from collections.abc import Iterator

import pytest

from sample_lookup import (
    Sample, find_sample, format_source, is_sample, read_for_analysis,
)


def test_first_matching_sample_can_be_false() -> None:
    first = Sample("K-1", 0)
    second = Sample("K-1", 42)
    assert not first
    assert is_sample(first)
    assert not is_sample("K-1")
    assert find_sample([first, second], "K-1") is first
    assert read_for_analysis([first, second], "K-1") == 0
    assert format_source(first) == "K-1: 0"
    assert format_source("brak") == "BRAK"


def test_lookup_failure_and_rejected_value_are_distinct() -> None:
    assert find_sample([], "K-1") is None
    with pytest.raises(LookupError, match="Brak próbki"):
        read_for_analysis([], "K-1")
    with pytest.raises(ValueError, match="Odczyt odrzucony"):
        read_for_analysis([Sample("K-1", -1)], "K-1")


def test_lookup_uses_the_name_and_stops() -> None:
    target = Sample("K", 0)

    def inputs() -> Iterator[Sample]:
        yield Sample("inna", 8)
        yield target
        raise AssertionError("wyszukiwanie trwa za długo")

    assert find_sample(inputs(), "K") is target
    assert find_sample([target], "brak") is None
    assert read_for_analysis([target], "K") == 0
