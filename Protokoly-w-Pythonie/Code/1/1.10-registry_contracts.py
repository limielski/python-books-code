from collections.abc import Sized
from typing import Protocol, get_protocol_members, is_protocol


class Reportable(Protocol):
    def report(self) -> str: ...


class Station:
    def __init__(self, station_id):
        self.station_id = station_id

    def report(self):
        return f"{self.station_id}: kalibracja zakończona"


def summaries(items):
    return [station.report() for station in items]


class Registry:
    def __init__(self, stations):
        self._stations = tuple(stations)

    def __len__(self):
        return len(self._stations)

    def __iter__(self):
        return iter(self._stations)


station = Station("S1")
station.__len__ = lambda: 5
assert station.__len__() == 5
try:
    len(station)
except TypeError:
    print("Długość pobieramy z typu obiektu")
else:
    raise AssertionError("Przypadkowa metoda instancji zadziałała")

registry = Registry([station, Station("S2")])
assert isinstance(registry, Sized)
assert is_protocol(Reportable)
assert get_protocol_members(Reportable) == {"report"}
print(len(registry), summaries(registry))
