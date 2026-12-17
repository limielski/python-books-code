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


class BrokenMeter(Meter):
    def report(self):
        return 21.3


class EmptyMeter(Meter):
    def report(self):
        return "   "


def checked_report(device):
    text = device.report()
    if not isinstance(text, str):
        raise TypeError("Raport musi być napisem")
    if not text.strip():
        raise ValueError("Raport jest pusty")
    return text


devices = (
    TemperatureMeter("T-01", 21.3),
    BrokenMeter("B-01", 0),
    EmptyMeter("E-01", 0),
)
for device in devices:
    try:
        print(checked_report(device))
    except (TypeError, ValueError) as error:
        print(type(error).__name__, str(error))
