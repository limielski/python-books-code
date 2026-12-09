import sys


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


def comparison(device, reference):
    return f"{device.report()} (wzorzec {reference})"


def compare_compatible(devices, references):
    return [comparison(device, reference)
            for device, reference in zip(devices, references, strict=True)]


def compare_with_map(devices, references):
    return list(map(comparison, devices, references, strict=True))


devices = [TemperatureMeter("T-01", 21.3), PressureMeter("P-01", 102.4)]
references = ["20 °C", "100 kPa"]
compare = compare_with_map if sys.version_info >= (3, 14) else compare_compatible
print(compare(devices, references))

short_references = ["20 °C"]
print("Zwykłe map:", len(list(map(comparison, devices, short_references))))
try:
    compare(devices, short_references)
except ValueError as error:
    print("Sprawdzenie długości:", type(error).__name__)
