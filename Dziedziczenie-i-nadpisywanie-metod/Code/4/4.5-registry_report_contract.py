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


def collect_reports(devices):
    reports = []
    for device in devices:
        reports.append(device.report())
    return reports


class MeterRegistry:
    def __init__(self):
        self._devices = []

    def add(self, device):
        self._devices.append(device)

    def reports(self):
        return collect_reports(self._devices)


temperature = TemperatureMeter("T-01", 21.3)
pressure = PressureMeter("P-01", 102.4)
generic = Meter("M-01", 7)


registry = MeterRegistry()
assert registry.reports() == []
registry.add(pressure)
registry.add(temperature)
registry.add(generic)

devices = (pressure, temperature, generic)
before = tuple((device.label, device.value) for device in devices)
expected = ["P-01: 102 kPa", "T-01: 21.3 °C", "M-01: 7"]
first = registry.reports()
assert first == expected
first.clear()
assert registry.reports() == expected
after = tuple((device.label, device.value) for device in devices)
assert before == after
print(registry.reports())
print("Zachowano kolejność, stan urządzeń i niezależną listę wyniku")
