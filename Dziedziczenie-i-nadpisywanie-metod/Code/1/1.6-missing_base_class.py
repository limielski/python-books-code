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


class TemperatureMeter:
    unit = "°C"


meter = TemperatureMeter()
print(meter.status())
