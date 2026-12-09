from collections.abc import Iterable
from dataclasses import dataclass, field


@dataclass
class Buffer:
    samples: list[int] = field(default_factory=list)

    @classmethod
    def from_samples(cls, samples: Iterable[int]):
        return cls(list(samples))


incoming = [1]
shared = Buffer(incoming)
owned = Buffer.from_samples(incoming)
incoming.append(2)
assert shared.samples is incoming and shared.samples == [1, 2]
assert owned.samples is not incoming and owned.samples == [1]
print("Współdzielony:", shared.samples, "skopiowany:", owned.samples)


class MutableMarker:
    def __init__(self):
        self.number = 0


@dataclass
class SharedDefault:
    marker: MutableMarker = MutableMarker()


one, two = SharedDefault(), SharedDefault()
one.marker.number = 9
assert two.marker.number == 9
print("Hashowalny obiekt domyślny może być mutowalny")
