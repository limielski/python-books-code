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


class VirtualSensor:
    def report(self):
        return "V-01: 18.5 °C (symulacja)"


meter = TemperatureMeter("T-01", 21.3)
print("Dokładnie Meter:", type(meter) is Meter)
print("Instancja rodziny Meter:", isinstance(meter, Meter))
print("Klasa z rodziny Meter:", issubclass(TemperatureMeter, Meter))
print("Klasa bazowa należy do rodziny:", issubclass(Meter, Meter))
print("Niezależna klasa:", issubclass(VirtualSensor, Meter))
print(
    "Jedna z dwóch rodzin:", isinstance(VirtualSensor(), (Meter, VirtualSensor))
)
