if not __debug__:
    raise RuntimeError("Ta próba wymaga asercji. Uruchom ją bez optymalizacji.")


class Meter:
    def __init__(self, label, value):
        self.label = label
        self.value = value

    def report(self):
        return f"{self.label}: {self.value}"


class TemperatureMeter(Meter):
    def report(self):
        return f"{self.label}: {self.value:.1f} °C"


class PressureMeter(Meter):
    def report(self):
        return f"{self.label}: {self.value:.0f} kPa"


class VirtualSensor:
    def report(self):
        return "V-01: 18.5 °C (symulacja)"


class InstalledMeters:
    def __init__(self):
        self._meters = []

    def add(self, meter):
        if not isinstance(meter, Meter):
            raise TypeError(
                "Rejestr przyjmuje wyłącznie mierniki z rodziny Meter"
            )
        self._meters.append(meter)

    def labels(self):
        return tuple(meter.label for meter in self._meters)


registry = InstalledMeters()
registry.add(Meter("M-01", 7))
registry.add(TemperatureMeter("T-01", 21.3))
before = registry.labels()
try:
    registry.add(VirtualSensor())
except TypeError as error:
    print(type(error).__name__)
else:
    raise AssertionError("Dopuszczono urządzenie spoza rodziny Meter")
assert registry.labels() == before == ("M-01", "T-01")
print(registry.labels())
