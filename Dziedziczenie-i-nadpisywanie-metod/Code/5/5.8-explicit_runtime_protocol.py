from typing import Protocol, runtime_checkable


@runtime_checkable
class ReportSource(Protocol):
    def report(self) -> str: ...


@runtime_checkable
class StatusSource(ReportSource, Protocol):
    def status(self) -> str: ...


class VirtualSensor:
    def report(self) -> str:
        return "T-01: 21.3 °C"

    def status(self) -> str:
        return "gotowy"


class NeedsPrecision(VirtualSensor):
    def report(self, precision) -> str:
        return f"Wynik: {precision}"


sensor = VirtualSensor()
print("Instancja:", isinstance(sensor, StatusSource))
print("Klasa:", issubclass(VirtualSensor, StatusSource))
print(sensor.report())

incompatible = NeedsPrecision()
print("Zgodność nazw:", isinstance(incompatible, StatusSource))
try:
    incompatible.report()
except TypeError as error:
    print("Wywołanie:", type(error).__name__)
