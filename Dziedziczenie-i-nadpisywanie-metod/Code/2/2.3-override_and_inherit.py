class Meter:
    def __init__(self, label, value):
        self.label = label
        self.value = value

    def status(self):
        return f"{self.label}: gotowy"

    def report(self):
        return f"{self.label}: {self.value}"


class TemperatureMeter(Meter):
    def report(self):
        return f"{self.label}: {self.value:.1f} °C"


class PressureMeter(Meter):
    def report(self):
        return f"{self.label}: {self.value:.0f} kPa"


temperature = TemperatureMeter("T-01", 21.26)
pressure = PressureMeter("P-01", 102.4)
temperature.value = 19.5
print(temperature.report())
print(pressure.report())
print(temperature.status())
print(temperature.report.__func__ is TemperatureMeter.report)
print(temperature.status.__func__ is Meter.status)
