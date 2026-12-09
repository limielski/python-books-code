import pytest

from sample_lookup import Sample, find_sample, format_source, read_for_analysis


def test_first_matching_sample_can_be_false():
    first = Sample("K-1", 0)
    second = Sample("K-1", 42)
    assert not first
    assert find_sample([first, second], "K-1") is first
    assert read_for_analysis([first, second], "K-1") == 0
    assert format_source(first) == "K-1: 0"
    assert format_source("brak") == "BRAK"


def test_lookup_failure_and_rejected_value_are_distinct():
    assert find_sample([], "K-1") is None
    with pytest.raises(LookupError, match="Brak próbki"):
        read_for_analysis([], "K-1")
    with pytest.raises(ValueError, match="Odczyt odrzucony"):
        read_for_analysis([Sample("K-1", -1)], "K-1")
