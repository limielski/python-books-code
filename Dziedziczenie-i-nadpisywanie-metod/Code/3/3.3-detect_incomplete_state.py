class Meter:
    def __init__(self, label, charge=100):
        if not isinstance(label, str):
            raise TypeError("Oznaczenie musi być napisem")
        if not label.strip():
            raise ValueError("Oznaczenie jest puste")
        if type(charge) is not int:
            raise TypeError("Poziom baterii musi być liczbą całkowitą")
        if not 0 <= charge <= 100:
            raise ValueError("Poziom baterii musi należeć do zakresu 0–100")
        self.label = label
        self.charge = charge
        self.events = []

    def status(self):
        return f"{self.label}: bateria {self.charge}%"


class TemperatureMeter(Meter):
    def __init__(self, sensor):
        self.sensor = sensor


meter = TemperatureMeter("PT100")
print(meter.sensor)
print(sorted(vars(meter)))
try:
    meter.status()
except AttributeError as error:
    print(type(error).__name__)
