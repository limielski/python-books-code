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


first = TemperatureMeter("T-01")
second = TemperatureMeter("T-02")
print(type(first).__name__)
print("__init__" in vars(TemperatureMeter))
print("status" in vars(TemperatureMeter))
print(first.status.__func__ is Meter.status)
print(first.status.__self__ is first)
first.start()
print(first.status())
print(second.status())
