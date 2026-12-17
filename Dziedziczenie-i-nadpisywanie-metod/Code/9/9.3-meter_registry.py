def validate_units(units):
    if type(units) is not int:
        raise TypeError("Poziom baterii musi być liczbą całkowitą")
    if units < 0:
        raise ValueError("Poziom baterii nie może być ujemny")


class Meter:
    capacity = 100

    def __init__(self, label, charge=100):
        if not isinstance(label, str):
            raise TypeError("Oznaczenie musi być napisem")
        if not label.strip():
            raise ValueError("Oznaczenie jest puste")
        validate_units(charge)
        if charge > self.capacity:
            raise ValueError("Poziom baterii przekracza pojemność")
        self.label = label
        self._charge = charge
        self.events = []

    def charge(self):
        return self._charge

    def status(self):
        return f"{self.label}: bateria {self.charge()}%"

    def report(self):
        return self.status()

    def drain(self, units):
        validate_units(units)
        withdrawn = min(units, self._charge)
        self._charge -= withdrawn
        return withdrawn

    def _accept_charge(self, units):
        if self._charge + units > self.capacity:
            return False
        self._charge += units
        return True


class TemperatureMeter(Meter):
    def __init__(self, label, charge=100, *, calibration_points=None):
        super().__init__(label, charge)
        if calibration_points is None:
            self.calibration_points = []
        else:
            self.calibration_points = list(calibration_points)

    def report(self):
        return f"{self.status()} | kalibracja: {len(self.calibration_points)}"


class PressureMeter(Meter):
    def __init__(self, label, charge=100, *, inspection_notes=None):
        super().__init__(label, charge)
        if inspection_notes is None:
            self.inspection_notes = []
        else:
            self.inspection_notes = list(inspection_notes)

    def report(self):
        return f"{self.status()} | uwagi: {len(self.inspection_notes)}"


class ChargePack:
    def __init__(self, units):
        validate_units(units)
        if units == 0:
            raise ValueError("Wkład musi zawierać ładunek")
        self._units = units
        self._used = False

    def is_used(self):
        return self._used

    def use_on(self, meter):
        if not isinstance(meter, Meter):
            raise TypeError("Wkład można zastosować tylko w mierniku")
        if self._used or not meter._accept_charge(self._units):
            return False
        self._used = True
        return True


class MeterRegistry:
    def __init__(self):
        self._meters = []

    def add(self, meter):
        if not isinstance(meter, Meter):
            raise TypeError("Rejestr przyjmuje wyłącznie mierniki")
        if any(known is meter for known in self._meters):
            return False
        self._meters.append(meter)
        return True

    def members(self):
        return tuple(self._meters)

    def reports(self):
        return [meter.report() for meter in self._meters]

    def lowest_charge(self):
        return min(self._meters, key=lambda meter: meter.charge(), default=None)


def make_registry():
    registry = MeterRegistry()
    registry.add(TemperatureMeter("T-01", 60, calibration_points=[0, 100]))
    registry.add(
        PressureMeter("P-01", 40, inspection_notes=["Sprawdzono przyłącze"])
    )
    return registry


def demonstrate():
    registry = make_registry()
    for line in registry.reports():
        print(line)
    selected = registry.lowest_charge()
    print("Wybrano:", selected.label)
    pack = ChargePack(15)
    print("Uzupełniono:", pack.use_on(selected), selected.charge())
    print("Ponowna próba:", pack.use_on(selected))


if __name__ == "__main__":
    demonstrate()
