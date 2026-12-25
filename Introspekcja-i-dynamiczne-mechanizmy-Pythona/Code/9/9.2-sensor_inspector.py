from dataclasses import dataclass
from inspect import getattr_static
from types import FunctionType


class Sensor:
    unit = "V"

    def __init__(self, code, number):
        self.code = code
        self._number = number
        self.reads = 0

    @property
    def reading(self):
        self.reads += 1
        return self._number

    def report(self):
        return f"{self.reading} {self.unit}"


class Relay(Sensor):
    pass


class CompactSensor:
    __slots__ = ("code", "reading")
    unit = "mV"

    def __init__(self, code):
        self.code = code

    def report(self):
        return f"{self.reading} {self.unit}"


@dataclass(frozen=True)
class Report:
    kind: str
    fields: tuple[str, ...]
    methods: tuple[str, ...]


MODELS = (Sensor, Relay, CompactSensor)
FIELDS = ("code", "reading", "unit")
METHODS = ("report",)


def approved_type(device):
    cls = type(device)
    if any(cls is model for model in MODELS):
        return cls
    raise TypeError("Nieobsługiwany typ urządzenia")


def describe_sensor(device):
    cls = approved_type(device)
    missing = object()
    fields = tuple(name for name in FIELDS
                   if getattr_static(device, name, missing) is not missing)

    # Tylko te dwa znane modele mają zwykły słownik instancji.
    namespace = {} if cls is CompactSensor else vars(device)
    methods = []
    for name in METHODS:
        raw = getattr_static(device, name, missing)
        if name not in namespace and type(raw) is FunctionType:
            methods.append(name)
    return Report(cls.__name__, fields, tuple(methods))


def read_measurement(device):
    approved_type(device)
    return device.reading


if __name__ == "__main__":
    relay = Relay("B", 12)
    description = describe_sensor(relay)
    expected = Report("Relay", ("code", "reading", "unit"), ("report",))
    if description != expected or relay.reads != 0:
        raise AssertionError("Sprawdź raport i licznik odczytów")
    print(description)
    print("Pomiar wykonany przez jawną operację:", read_measurement(relay))
    if relay.reads != 1:
        raise AssertionError("Wymagany jeden pomiar")
