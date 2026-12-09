class Meter:
    unit = "jedn."

    def __init__(self, label, value):
        self.label = label
        self.value = value

    def status(self):
        return f"{self.label}: gotowy"

    def report(self):
        return f"{self.label}: {self.value} {self.unit}"


class TemperatureMeter(Meter):
    unit = "°C"


class PressureMeter(Meter):
    unit = "kPa"

    def report(self):
        return f"{self.label}: {self.value:.0f} {self.unit}"


temperature = TemperatureMeter("T-01", 21.26)
pressure = PressureMeter("P-01", 102.4)
print(temperature.report())
print(pressure.report())
print(temperature.report.__func__ is Meter.report)
print(pressure.report.__func__ is Meter.report)
