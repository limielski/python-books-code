if not __debug__:
    raise RuntimeError("Ta próba wymaga asercji. Uruchom ją bez optymalizacji.")


class Meter:
    def __init__(self, label):
        self.label = label
        self.charge = 50

    def set_charge(self, charge):
        if type(charge) is not int:
            raise TypeError("Poziom baterii musi być liczbą całkowitą")
        if not 0 <= charge <= 100:
            raise ValueError("Poziom baterii musi należeć do zakresu 0–100")
        self.charge = charge

    def status(self):
        return f"{self.label}: bateria {self.charge}%"


def verify_meter(meter):
    try:
        meter.set_charge(0)
    except ValueError:
        return "odrzucono poprawną wartość 0"
    if meter.charge != 0:
        return "stan nie odpowiada ustawionej wartości"

    meter.set_charge(100)
    if meter.charge != 100 or not isinstance(meter.status(), str):
        return "niespełniony warunek końcowy"

    for value, expected in ((101, ValueError), (True, TypeError)):
        try:
            meter.set_charge(value)
        except expected:
            if meter.charge != 100:
                return "zmiana stanu po odmowie"
        else:
            return "dopuszczono błędną wartość"

    return "zgodny kontrakt"


class TemperatureMeter(Meter):
    def status(self):
        return f"Temperatura: {super().status()}"


class PressureMeter(Meter):
    def status(self):
        return f"Ciśnienie: {super().status()}"


for meter_type in (Meter, TemperatureMeter, PressureMeter):
    meter = meter_type("M-01")
    result = verify_meter(meter)
    assert result == "zgodny kontrakt"
    print(meter_type.__name__, result)
    print(meter.status())
