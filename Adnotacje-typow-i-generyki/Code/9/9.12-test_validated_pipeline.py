from collections.abc import Callable
from typing import cast, get_args, get_type_hints
from unittest.mock import Mock

import pytest

from reading_journal import Journal
from sample_lookup import Sample
from sample_records import ReadingReport
from validated_pipeline import Level, SampleId, require_level, save_update


@pytest.fixture
def prepared() -> tuple[Sample, Journal[ReadingReport]]:
    return Sample("K-1", 40), Journal[ReadingReport]()


def test_metadata_is_descriptive_and_real_validation_checks_exact_type() -> None:
    hints = get_type_hints(require_level, include_extras=True)
    assert hints["return"] is Level
    assert get_args(Level.__value__) == (int, "zakres 0–100")
    for value in (True, "42"):
        with pytest.raises(TypeError):
            require_level(value)
    with pytest.raises(ValueError):
        require_level(101)
    assert require_level(0) == 0


def test_validation_precedes_write_and_notification(
    prepared: tuple[Sample, Journal[ReadingReport]],
) -> None:
    sample, journal = prepared
    calls: list[ReadingReport] = []
    with pytest.raises(ValueError):
        save_update(
            [sample], SampleId("K-1"), 42, journal,
            lambda _: 101, calls.append,
        )
    with pytest.raises(LookupError):
        save_update(
            [sample], SampleId("brak"), 42, journal,
            lambda value: value, calls.append,
        )
    wrong = cast(Callable[[ReadingReport], None], object())
    with pytest.raises(TypeError, match="wywoływalni"):
        save_update(
            [sample], SampleId("K-1"), 42, journal,
            lambda value: value, wrong,
        )
    assert journal.snapshot() == () and calls == [] and sample.value == 40


def test_success_returns_the_same_record_the_journal_contains(
    prepared: tuple[Sample, Journal[ReadingReport]],
) -> None:
    sample, journal = prepared
    calls: list[ReadingReport] = []
    entry = save_update(
        [sample], SampleId("K-1"), 40, journal,
        lambda value: value + 2, calls.append,
    )
    assert sample.value == 42
    assert entry is calls[0] is journal.require_latest()
    old = journal.snapshot()
    entry["value"] = 43
    assert old[0]["value"] == 43 and sample.value == 42


def test_failure_of_notification_does_not_undo_write(
    prepared: tuple[Sample, Journal[ReadingReport]],
) -> None:
    sample, journal = prepared
    error = OSError("odbiorca")

    def fail(_: ReadingReport) -> None:
        raise error

    with pytest.raises(OSError) as caught:
        save_update(
            [sample], SampleId("K-1"), 42, journal,
            lambda value: value, fail,
        )
    assert caught.value is error and sample.value == 42
    assert journal.require_latest() == ReadingReport(name="K-1", value=42)


def test_wrong_callback_arity_fails_after_write(
    prepared: tuple[Sample, Journal[ReadingReport]],
) -> None:
    sample, journal = prepared
    wrong = cast(Callable[[ReadingReport], None], lambda: None)
    with pytest.raises(TypeError):
        save_update(
            [sample], SampleId("K-1"), 42, journal,
            lambda value: value, wrong,
        )
    assert sample.value == 42 and journal.require_latest()["value"] == 42


def test_level_includes_both_endpoints() -> None:
    assert require_level(0) == 0
    assert require_level(100) == 100
    for value in (-1, 101):
        with pytest.raises(ValueError):
            require_level(value)


def test_invalid_input_never_reaches_transform(
    prepared: tuple[Sample, Journal[ReadingReport]],
) -> None:
    sample, journal = prepared
    convert = Mock(return_value=42)
    notify = Mock()
    cases = [(True, TypeError), ("42", TypeError),
             (-1, ValueError), (101, ValueError)]
    for value, error in cases:
        with pytest.raises(error):
            save_update(
                [sample], SampleId("K-1"), value, journal, convert, notify,
            )
    convert.assert_not_called()
    notify.assert_not_called()
    assert sample.value == 40 and journal.snapshot() == ()


def test_one_notification_after_both_writes(
    prepared: tuple[Sample, Journal[ReadingReport]],
) -> None:
    sample, journal = prepared
    seen: list[ReadingReport] = []

    def observe(record: ReadingReport) -> None:
        assert sample.value == 45
        assert journal.require_latest() is record
        seen.append(record)

    entry = save_update(
        [sample], SampleId("K-1"), 42, journal, lambda x: x + 3, observe,
    )
    assert entry == ReadingReport(name="K-1", value=45)
    assert len(seen) == 1 and seen[0] is entry
    assert journal.snapshot() == (entry,)
