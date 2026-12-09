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


class Sensor:
    def __init__(self, label, value):
        self.label = label
        self.value = value

    def read(self):
        return self.value


class OffsetSensor(Sensor):
    def __init__(self, label, value, offset):
        super().__init__(label, value)
        self.offset = offset

    def read(self):
        return super().read() + self.offset


class TemperatureMeter(Meter):
    def __init__(self, label):
        super().__init__(label)
        self.last_reading = None
        self._sensor = None

    def attach(self, sensor):
        if not isinstance(sensor, Sensor):
            raise TypeError("Oczekiwano czujnika z rodziny Sensor")
        self._sensor = sensor

    def sample(self):
        if self._sensor is None:
            raise RuntimeError("Brak czujnika")
        value = self._sensor.read()
        self.last_reading = value
        return value


class CounterfeitMeter(Sensor):
    pass


wrong = CounterfeitMeter("T-00", 21)
print("Błędna hierarchia:", isinstance(wrong, Sensor))

meter = TemperatureMeter("T-01")
original_meter = meter
meter.attach(Sensor("S-01", 21))
print("Pierwszy odczyt:", meter.sample())
meter.set_charge(80)
meter.attach(OffsetSensor("S-02", 21, 2))
print("Drugi odczyt:", meter.sample())
print("Ten sam miernik:", original_meter is meter, meter.label, meter.charge)
print("Miernik należy do Meter:", isinstance(meter, Meter))
print("Miernik należy do Sensor:", isinstance(meter, Sensor))
