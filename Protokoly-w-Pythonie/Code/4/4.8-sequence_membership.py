from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Reading:
    label: str
    value: int


class Readings(Sequence):
    def __init__(self, entries):
        self._entries = tuple(entries)

    def __len__(self):
        return len(self._entries)

    def __getitem__(self, index):
        if isinstance(index, slice):
            return type(self)(self._entries[index])
        return self._entries[index]

    def contains_label(self, label):
        return any(entry.label == label for entry in self)


first = Reading("A", 10)
last = Reading("A", 18)
readings = Readings([first, Reading("B", 15), first, last])
assert readings[-1] == last
assert isinstance(readings[::-2], Readings)
assert list(readings[::-2]) == [last, readings[1]]
assert readings.count(first) == 2
assert list(reversed(readings))[0] == last
assert "A" not in readings and readings.contains_label("A")
assert Reading("A", 99) not in readings
print(len(readings), readings.count(first), readings[-1])
