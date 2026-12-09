from collections.abc import Callable, Iterable
from typing import Annotated, NewType

from reading_journal import Journal
from sample_lookup import Sample, require_sample
from sample_records import ReadingReport, report

SampleId = NewType("SampleId", str)
type Level = Annotated[int, "zakres 0–100"]


def require_level(value: object) -> Level:
    if type(value) is not int:
        raise TypeError("Poziom musi być dokładnie typu int")
    if not 0 <= value <= 100:
        raise ValueError("Poziom poza zakresem")
    return value


def save_update(
    samples: Iterable[Sample],
    identifier: SampleId,
    requested: object,
    journal: Journal[ReadingReport],
    transform: Callable[[int], int],
    notify: Callable[[ReadingReport], None],
) -> ReadingReport:
    if not callable(transform) or not callable(notify):
        raise TypeError("Wykonawcy muszą być wywoływalni")
    sample = require_sample(samples, identifier)
    incoming = require_level(requested)
    candidate = require_level(transform(incoming))
    sample.value = candidate
    entry = report(sample)
    journal.append(entry)
    notify(entry)
    return entry
