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


class EarlyMeter(Meter):
    def __init__(self, label, *, sensor):
        self.display_label = f"{self.label}/{sensor}"
        super().__init__(label)


class TemperatureMeter(Meter):
    def __init__(self, label, *, sensor):
        super().__init__(label)
        self.display_label = f"{self.label}/{sensor}"


try:
    EarlyMeter("T-01", sensor="PT100")
except AttributeError as error:
    print(type(error).__name__)
print(TemperatureMeter("T-01", sensor="PT100").display_label)
