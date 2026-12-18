import builtins
from types import MappingProxyType

from processing_station import Calibration, ProcessingStation


class OperationRegistry:
    def __init__(self):
        self._operations = {}

    def register(self, name, action):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Nazwa operacji jest wymagana")
        if name in self._operations:
            raise ValueError("Operacja już istnieje")
        if not callable(action):
            raise TypeError("Operacja musi być wywoływalna")
        self._operations[name] = action

    def freeze(self):
        if hasattr(builtins, "frozendict"):
            return builtins.frozendict(self._operations)
        return MappingProxyType(dict(self._operations))


class Session:
    def __init__(self, registry):
        self._operations = registry.freeze()

    def run(self, name, target, sample):
        try:
            action = self._operations[name]
        except KeyError as error:
            raise ValueError("Nieznana operacja") from error
        action(target, sample)


class CalibrateSample:
    def __init__(self, offset):
        self.offset = offset

    def __call__(self, target, specimen):
        if not isinstance(target, ProcessingStation):
            raise TypeError("Operacja wymaga stanowiska")
        target.process(specimen, Calibration(self.offset))


def record_reading(target, specimen):
    if not isinstance(target, ProcessingStation):
        raise TypeError("Operacja wymaga stanowiska")
    if not target.store.contains(specimen):
        raise ValueError("Brak tego egzemplarza próbki")
    target.set_value(specimen.value)
