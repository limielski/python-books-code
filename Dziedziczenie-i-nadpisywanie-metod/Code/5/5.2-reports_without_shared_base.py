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


def collect_reports(devices):
    reports = []
    for device in devices:
        reports.append(device.report())
    return reports


print(collect_reports([TemperatureMeter("T-01", 21.3), VirtualSensor()]))
print(isinstance(VirtualSensor(), Meter))
