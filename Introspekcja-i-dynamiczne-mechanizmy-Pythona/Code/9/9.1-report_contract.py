from dataclasses import dataclass


@dataclass(frozen=True)
class Report:
    kind: str
    fields: tuple[str, ...]
    methods: tuple[str, ...]


reference = Report("Sensor", ("code", "reading", "unit"), ("report",))
equivalent = Report("Sensor", ("code", "reading", "unit"), ("report",))
assert reference == equivalent and reference is not equivalent
print(reference)
