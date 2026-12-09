class Meter:
    def __init__(self, label, value):
        self.label = label
        self.value = value

    def report(self):
        return f"{self.label}: {self.value}"


class TemperatureMeter(Meter):
    def report(self):
        return f"{self.label}: {self.value:.1f} °C"


class PressureMeter(Meter):
    def report(self):
        return f"{self.label}: {self.value:.0f} kPa"


class HumidityMeter(Meter):
    def report(self):
        return f"{self.label}: {self.value:.0f} % RH"


temperature = TemperatureMeter("T-01", 21.3)
pressure = PressureMeter("P-01", 102.4)
generic = Meter("M-01", 7)


humidity = HumidityMeter("H-01", 41.0)
for device in (pressure, temperature, generic, temperature, humidity):
    method = device.report
    print(method.__self__ is device, method.__func__.__qualname__, method())
