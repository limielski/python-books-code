from dataclasses import dataclass


@dataclass(frozen=True)
class Reading:
    label: str
    volts: float

    def report(self):
        return f"{self.label}: {self.volts:.2f} V"

    def __str__(self):
        return self.report()

    def __format__(self, spec):
        if spec == "":
            return str(self)
        if spec in {"V", "mV"}:
            factor = 1000 if spec == "mV" else 1
            return f"{self.volts * factor:.2f} {spec}"
        raise ValueError(f"Nieznany format odczytu: {spec!r}")


reading = Reading("Wejście A", 1.25)
assert str(reading) == reading.report()
print(reading)
print([reading])
print(f"{reading:mV}")
assert f"{reading!r}" == repr(reading)
try:
    format(reading, "kg")
except ValueError:
    print("Odrzucono nieobsługiwaną jednostkę")
else:
    raise AssertionError("Niepoprawna jednostka została przyjęta")
