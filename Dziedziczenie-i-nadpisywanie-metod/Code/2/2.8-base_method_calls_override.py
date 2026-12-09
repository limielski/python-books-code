class Meter:
    def __init__(self, label, value):
        self.label = label
        self.value = value

    def status(self):
        return f"{self.label}: gotowy"

    def report(self):
        return f"{self.label}: {self.value}"

    def line_for_panel(self):
        return f"[{self.status()}] {self.report()}"


class TemperatureMeter(Meter):
    def report(self):
        return f"{self.label}: {self.value:.1f} °C"


class PressureMeter(Meter):
    def report(self):
        return f"{self.label}: {self.value:.0f} kPa"


temperature = TemperatureMeter("T-01", 21.26)
print(temperature.line_for_panel())
print(Meter.line_for_panel(temperature))
print(Meter.report(temperature))
