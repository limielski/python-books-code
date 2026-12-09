class Meter:
    def __init__(self, label):
        self.label = label


class BadReturnMeter(Meter):
    def __init__(self, label):
        super().__init__(label)
        return self


class InvalidSensorMeter(Meter):
    def __init__(self, label, *, sensor):
        super().__init__(label)
        if not sensor:
            raise ValueError("Brak oznaczenia czujnika")
        self.sensor = sensor


try:
    BadReturnMeter("T-01")
except TypeError as error:
    print(type(error).__name__)

current = Meter("M-01")
try:
    current = InvalidSensorMeter("T-02", sensor="")
except ValueError as error:
    print(type(error).__name__)
print(current.label)
