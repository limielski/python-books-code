class Meter:
    def __init__(self, label, value):
        self.label = label
        self.value = value

    def status(self):
        return f"{self.label}: gotowy"

    def report(self):
        return f"{self.label}: {self.value}"


class TemperatureMeter(Meter):
    def repport(self):
        return f"{self.label}: {self.value:.1f} °C"


temperature = TemperatureMeter("T-01", 21.26)
print(temperature.report())
print(temperature.repport())
