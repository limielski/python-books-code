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
MISSING = object()


def approved_type(device):
    cls = type(device)
    if any(cls is model for model in MODELS):
        return cls
    raise TypeError("Nieobsługiwany typ urządzenia")


def describe_sensor(device):
    cls = approved_type(device)
    fields = tuple(name for name in FIELDS
                   if getattr_static(device, name, MISSING) is not MISSING)
    methods = tuple(name for name in METHODS
                    if type(getattr_static(device, name, MISSING)) is FunctionType)
    return Report(cls.__name__, fields, methods)


def read_measurement(device):
    approved_type(device)
    return device.reading


if __name__ == "__main__":
    relay = Relay("B", 12)
    description = describe_sensor(relay)
    assert description == Report("Relay", ("code", "reading", "unit"), ("report",))
    assert relay.reads == 0
    print(description)
    print("Pomiar wykonany przez jawną operację:", read_measurement(relay))
    assert relay.reads == 1
