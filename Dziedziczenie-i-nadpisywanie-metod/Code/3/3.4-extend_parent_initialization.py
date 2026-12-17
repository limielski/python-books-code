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
    def __init__(self, label, *, sensor, charge=100, calibration_points=None):
        super().__init__(label, charge=charge)
        self.sensor = sensor
        if calibration_points is None:
            self.calibration_points = []
        else:
            self.calibration_points = list(calibration_points)


meter = TemperatureMeter("T-01", sensor="PT100", charge=80)
print(meter.status())
print(meter.sensor, meter.calibration_points)
