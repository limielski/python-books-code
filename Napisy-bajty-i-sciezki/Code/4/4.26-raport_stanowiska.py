from dataclasses import dataclass
from math import isfinite


@dataclass
class Station:
    name: str
    readings: int


def format_fraction(value: float, places: int = 2) -> str:
    if type(value) not in (int, float):
        raise TypeError("oczekiwano liczby")
    if not 0 <= value <= 1 or not isfinite(value):
        raise ValueError("ułamek musi należeć do [0, 1]")
    if type(places) is not int:
        raise TypeError("precyzja musi być liczbą całkowitą")
    if not 0 <= places <= 6:
        raise ValueError("precyzja musi należeć do [0, 6]")
    return f"{value:.{places}%}"


def report_row(station: Station, fraction: float, places: int = 2) -> str:
    return f"{station.name:<12} {station.readings:>3d} {format_fraction(fraction, places):>9}"


def diagnostic_label(station: Station) -> str:
    return f"oznaczenie={station.name!r}"
