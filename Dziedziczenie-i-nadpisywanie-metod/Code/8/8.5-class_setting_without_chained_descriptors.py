class LegacyMeter:
    @classmethod
    @property
    def default_charge(cls):
        return 100


class Meter:
    default_charge = 100

    def __init__(self, label):
        self.label = label
        self.charge = self.default_charge


class TemperatureMeter(Meter):
    default_charge = 80


print("Stary zapis zwraca liczbę:", isinstance(LegacyMeter.default_charge, int))
print("Ustawienie bazy:", Meter.default_charge)
print("Ustawienie potomka:", TemperatureMeter.default_charge)
print("Stan nowej instancji:", TemperatureMeter("T-01").charge)
