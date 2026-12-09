class TemperatureMeter:
    unit = "°C"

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


class PressureMeter:
    unit = "kPa"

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


temperature = TemperatureMeter("T-01")
pressure = PressureMeter("P-01")
temperature.start()
print(temperature.status())
print(pressure.status())
