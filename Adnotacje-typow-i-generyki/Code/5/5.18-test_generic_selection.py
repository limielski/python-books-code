import pytest

from generic_selection import added_entry, first_match, legacy_first, require_last
from sample_lookup import Sample


def test_generic_selection_retains_the_original_type_and_identity():
    first = Sample("A", 0)
    second = Sample("B", 2)
    assert first_match([first, second], lambda item: item.value >= 0) is first
    assert legacy_first([first, second], lambda item: item.value >= 0) is first
    assert first_match(["", "B"], lambda item: item == "") == ""
    assert first_match([0, 1], lambda item: item == 0) == 0
    assert first_match([], lambda _: True) is None


def test_exception_from_predicate_is_not_a_missing_result():
    error = ValueError("błąd predykatu")

    def fail(_: str) -> bool:
        raise error

    with pytest.raises(ValueError) as caught:
        first_match(["A"], fail)
    assert caught.value is error


def test_entries_allow_none_and_keep_the_original_sequence():
    old: tuple[str | None, ...] = ("A",)
    current = added_entry(old, None)
    assert old == ("A",) and current == ("A", None)
    assert require_last(current) is None
    with pytest.raises(LookupError):
        require_last(())
