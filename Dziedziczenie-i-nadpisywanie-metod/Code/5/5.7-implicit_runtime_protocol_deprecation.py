from typing import Protocol, runtime_checkable
from warnings import catch_warnings, simplefilter


@runtime_checkable
class ReportSource(Protocol):
    def report(self) -> str: ...


class StatusSource(ReportSource, Protocol):
    def status(self) -> str: ...


class VirtualSensor:
    def report(self) -> str:
        return "T-01: 21.3 °C"

    def status(self) -> str:
        return "gotowy"


with catch_warnings(record=True) as notices:
    simplefilter("always", DeprecationWarning)
    print("Instancja:", isinstance(VirtualSensor(), StatusSource))
    print("Klasa:", issubclass(VirtualSensor, StatusSource))

print("Ostrzeżenia:", [notice.category.__name__ for notice in notices])
