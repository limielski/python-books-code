from typing import NotRequired, ReadOnly, TypedDict

from sample_lookup import Sample


class ReadingReport(TypedDict):
    name: ReadOnly[str]
    value: int
    note: NotRequired[str | None]


class ReadingPatch(TypedDict, total=False):
    value: int
    note: str | None


def report(sample: Sample) -> ReadingReport:
    return {"name": sample.name, "value": sample.value}


def updated(record: ReadingReport, patch: ReadingPatch) -> ReadingReport:
    result: ReadingReport = record.copy()
    if "value" in patch:
        result["value"] = patch["value"]
    if "note" in patch:
        result["note"] = patch["note"]
    return result


def display_note(record: ReadingReport) -> str:
    if "note" not in record:
        return "bez pola"
    if record["note"] is None:
        return "brak notatki"
    return record["note"]
