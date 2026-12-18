from collections.abc import Iterable, Mapping, Sequence
from types import MappingProxyType

from sample_lookup import Sample


def snapshot(samples: Iterable[Sample]) -> tuple[Sample, ...]:
    return tuple(samples)


def group(samples: Iterable[Sample]) -> Mapping[str, tuple[Sample, ...]]:
    working: dict[str, list[Sample]] = {}
    for sample in samples:
        working.setdefault(sample.name, []).append(sample)
    groups = {name: tuple(items) for name, items in working.items()}
    return MappingProxyType(groups)


def first_measurement(samples: Sequence[Sample]) -> tuple[str, int] | None:
    if not samples:
        return None
    return samples[0].name, samples[0].value


def find_group(
    index: Mapping[str, tuple[Sample, ...]], name: str
) -> tuple[Sample, ...]:
    return index.get(name, ())
