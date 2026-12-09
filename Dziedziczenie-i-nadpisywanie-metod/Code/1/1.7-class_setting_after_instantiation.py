class Meter:
    interval = 10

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
    pass


class PressureMeter(Meter):
    interval = 5


temperature = TemperatureMeter("T-01")
pressure = PressureMeter("P-01")

Meter.interval = 12
print(temperature.interval, pressure.interval)
TemperatureMeter.interval = 8
print(temperature.interval, Meter.interval)
del TemperatureMeter.interval
print(temperature.interval, pressure.interval)
