from typing import cast

import pytest

from reading_journal import Journal, LegacyJournal, count_entries
from sample_lookup import Sample


def test_journal_copies_structure_and_preserves_duplicate_references():
    sample = Sample("A", 0)
    source = [sample, sample]
    first = Journal(source)
    second = LegacyJournal(source)
    first.append(Sample("B", 42))
    sample.value = 7

    assert len(source) == count_entries(second.snapshot()) == 2
    assert len(first.snapshot()) == 3
    assert first.snapshot()[0] is first.snapshot()[1] is second.snapshot()[0]
    assert second.snapshot()[1].value == 7


def test_falsy_values_and_none_are_entries_not_empty_structure():
    journal = Journal[object]()
    assert journal.latest() is None
    with pytest.raises(LookupError):
        journal.require_latest()

    for item in (0, False, "", None):
        journal.append(item)
        assert journal.require_latest() is item
        assert journal.latest() is item
    assert len(journal.snapshot()) == 4


def test_type_parameter_does_not_validate_at_runtime():
    journal = Journal[int]()
    unvalidated = cast(int, "obca wartość")
    journal.append(unvalidated)
    assert type(journal.require_latest()) is str
