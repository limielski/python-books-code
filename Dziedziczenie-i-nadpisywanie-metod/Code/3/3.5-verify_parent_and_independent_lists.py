if not __debug__:
    raise RuntimeError("Ta próba wymaga asercji. Uruchom ją bez optymalizacji.")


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


first = TemperatureMeter("T-01", sensor="PT100")
second = TemperatureMeter("T-02", sensor="PT100", calibration_points=None)
first.events.append("włączono")
first.calibration_points.append(0)
assert second.events == [] and second.calibration_points == []
print("Odrębne listy:", first.events is not second.events,
      first.calibration_points is not second.calibration_points)

supplied = [0, 100]
third = TemperatureMeter("T-03", sensor="PT100", calibration_points=supplied)
fourth = TemperatureMeter("T-04", sensor="PT100", calibration_points=supplied)
supplied.append(50)
third.calibration_points.append(20)
assert fourth.calibration_points == [0, 100]
print("Lista wejściowa:", supplied)
print("Dwa odczyty:", third.calibration_points, fourth.calibration_points)

empty = TemperatureMeter("T-05", sensor="PT100", calibration_points=[])
from_iterator = TemperatureMeter(
    "T-06", sensor="PT100", calibration_points=iter([10, 30])
)
assert (
    empty.calibration_points == []
    and from_iterator.calibration_points == [10, 30]
)

for label, charge, expected in (("", 80, ValueError), ("T-07", 101, ValueError),
                                ("T-08", True, TypeError)):
    try:
        TemperatureMeter(label, sensor="PT100", charge=charge)
    except expected:
        continue
    raise AssertionError(f"Nie odrzucono {label!r}, {charge!r}")
print("Sprawdzono wejście i walidację bazy")
