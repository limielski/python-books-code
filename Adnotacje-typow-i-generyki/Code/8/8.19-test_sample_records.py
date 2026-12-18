from reading_journal import Journal
from sample_lookup import Sample
from sample_records import ReadingReport, display_note, report, updated


def test_report_is_a_separate_record_of_values() -> None:
    sample = Sample("K-1", 42)
    record = report(sample)
    sample.value = 43
    assert record["value"] == 42
    assert display_note(record) == "bez pola"
    assert display_note(updated(record, {"note": None})) == "brak notatki"
    assert display_note(updated(record, {"note": ""})) == ""


def test_patch_changes_only_the_copy_and_preserves_required_fields() -> None:
    original = report(Sample("K-1", 42))
    changed = updated(original, {"value": 44, "note": "ustabilizowano"})
    assert changed == ReadingReport(name="K-1", value=44, note="ustabilizowano")
    assert original == ReadingReport(name="K-1", value=42)
    assert original is not changed


def test_tuple_snapshot_keeps_live_references_to_records() -> None:
    first = report(Sample("K-1", 42))
    journal = Journal[ReadingReport]([first])
    snapshot = journal.snapshot()
    journal.append(report(Sample("K-2", 7)))
    first["value"] = 43
    assert len(snapshot) == 1 and snapshot[0] is first
    assert snapshot[0]["value"] == 43


def test_patch_respects_omitted_fields_and_zero() -> None:
    old: ReadingReport = {"name": "K", "value": 41, "note": "opis"}
    new = updated(old, {"value": 0})
    assert new["value"] == 0
    assert display_note(new) == "opis"
    cleared = updated(old, {"note": None})
    assert cleared["value"] == 41 and cleared["note"] is None
    assert updated(old, {}) == old
    assert old["value"] == 41 and old["note"] == "opis"


def test_report_keeps_the_original_name() -> None:
    sample = Sample("S", 0)
    record = report(sample)
    sample.name = "T"
    assert record["name"] == "S" and record["value"] == 0
