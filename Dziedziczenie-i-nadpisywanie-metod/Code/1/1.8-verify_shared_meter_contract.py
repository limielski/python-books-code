if not __debug__:
    raise RuntimeError("Ta próba wymaga asercji. Uruchom ją bez optymalizacji.")


class Meter:

    def __init__(self, label):
        if not isinstance(label, str):
            raise TypeError("Oznaczenie musi być napisem")
        if not label.strip():
            raise ValueError("Oznaczenie jest puste")
        self.label = label
        self.active = False

    def start(self):
        self.active = True

    def status(self):
        state = "aktywny" if self.active else "wyłączony"
        return f"{self.label}: {state}"


class TemperatureMeter(Meter):
    unit = "°C"


class PressureMeter(Meter):
    unit = "kPa"


def verify_meter(meter_type):
    first = meter_type("A")
    second = meter_type("B")
    assert first.status() == "A: wyłączony"
    first.start()
    first.start()
    assert first.status() == "A: aktywny"
    assert second.status() == "B: wyłączony"

    for invalid, expected in (
        ("", ValueError), ("  ", ValueError), (10, TypeError)
    ):
        try:
            meter_type(invalid)
        except expected:
            continue
        raise AssertionError(f"Nie odrzucono {invalid!r}")


for meter_type in (Meter, TemperatureMeter, PressureMeter):
    verify_meter(meter_type)
print("Sprawdzono kontrakt trzech klas")
