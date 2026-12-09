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


class NonzeroMeter(Meter):
    def set_charge(self, charge):
        if charge == 0:
            raise ValueError("Nie przyjmuję zera")
        super().set_charge(charge)


class IgnoringMeter(Meter):
    def set_charge(self, charge):
        if charge != 0:
            super().set_charge(charge)


for meter_type in (NonzeroMeter, IgnoringMeter):
    meter = meter_type("M-01")
    print(isinstance(meter, Meter), verify_meter(meter))
