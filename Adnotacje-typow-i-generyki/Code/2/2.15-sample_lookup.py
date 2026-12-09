from collections.abc import Iterable
from dataclasses import dataclass
from typing import TypeIs


@dataclass
class Sample:
    name: str
    value: int

    def __bool__(self) -> bool:
        return bool(self.value)


def find_sample(samples: Iterable[Sample], name: str) -> Sample | None:
    for sample in samples:
        if sample.name == name:
            return sample
    return None


def require_sample(samples: Iterable[Sample], name: str) -> Sample:
    sample = find_sample(samples, name)
    if sample is None:
        raise LookupError(f"Brak próbki {name}")
    return sample


def is_sample(value: Sample | str) -> TypeIs[Sample]:
    return isinstance(value, Sample)


def format_source(value: Sample | str) -> str:
    if is_sample(value):
        return f"{value.name}: {value.value}"
    return value.upper()


def read_for_analysis(samples: Iterable[Sample], name: str) -> int:
    sample = require_sample(samples, name)
    if sample.value < 0:
        raise ValueError("Odczyt odrzucony")
    return sample.value
