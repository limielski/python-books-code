from dataclasses import dataclass


@dataclass(frozen=True)
class Volts:
    value: float

    def __add__(self, other):
        if not isinstance(other, Volts):
            return NotImplemented
        return Volts(self.value + other.value)


class MeterInput(Volts):
    def __radd__(self, other):
        if not isinstance(other, Volts):
            return NotImplemented
        return MeterInput(other.value + self.value)


first = Volts(2.0)
reading = first + MeterInput(0.5)
assert type(reading) is MeterInput
old = first
first += Volts(1.0)
assert (first.value, old.value) == (3.0, 2.0)
assert Volts.__add__(old, 1) is NotImplemented
try:
    old + 1
except TypeError:
    print(reading, first, old)
else:
    raise AssertionError("Niejawnie przyjęto jednostkę liczby")
