from measurement_contract import project
from reading_journal import Journal
from sample_lookup import Sample, find_sample
from sample_records import ReadingReport


def invalid_calls(samples: list[Sample]) -> None:
    project("40", "2")                  # expect: arg-type arg-type
    counts = Journal[int]()
    counts.append("42")                 # expect: arg-type
    item = find_sample(samples, "K-1")
    print(item.value)                   # expect: union-attr
    report: ReadingReport = {"name": "K-1"}  # expect: typeddict-item
    report["name"] = "K-2"               # expect: typeddict-readonly-mutated
