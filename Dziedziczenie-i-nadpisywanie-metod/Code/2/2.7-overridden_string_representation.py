class Meter:
    def __init__(self, label, value):
        self.label = label
        self.value = value

    def status(self):
        return f"{self.label}: gotowy"

    def report(self):
        return f"{self.label}: {self.value}"

    def __str__(self):
        return f"Miernik {self.label}"


class TemperatureMeter(Meter):
    def __str__(self):
        return f"Temperatura {self.label}"


meter = TemperatureMeter("T-01", 21.26)
print(meter)
print(Meter.__str__(meter))
print(meter.status())
