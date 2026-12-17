if not __debug__:
    raise RuntimeError("Ta próba wymaga asercji. Uruchom ją bez optymalizacji.")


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


meter = TemperatureMeter("T-01")
try:
    meter.sample()
except RuntimeError as error:
    assert meter.last_reading is None
    print("Brak czujnika:", type(error).__name__)
else:
    raise AssertionError("Brak czujnika powinien przerwać odczyt")

original = Sensor("S-01", 21)
meter.attach(original)
print("Odczyt przed wymianą:", meter.sample())
try:
    meter.attach(object())
except TypeError as error:
    assert meter.last_reading == 21
    print("Odmowa wymiany:", type(error).__name__)
else:
    raise AssertionError("Przyjęto obiekt spoza rodziny Sensor")

original.value = 22
print("Odczyt po odmowie:", meter.sample())
assert meter.last_reading == 22
