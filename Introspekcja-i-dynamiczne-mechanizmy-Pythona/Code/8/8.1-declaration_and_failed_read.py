from inspect import getattr_static


class MissingSample(Exception):
    pass


class Gauge:
    def __init__(self):
        self.reads = 0

    @property
    def reading(self):
        self.reads += 1
        raise AttributeError("Pusta próbka w starszym sterowniku")

    @property
    def signal(self):
        self.reads += 1
        raise MissingSample("Pusta próbka")


gauge = Gauge()
declared = getattr_static(gauge, "reading")
if declared is not vars(Gauge)["reading"] or gauge.reads != 0:
    raise AssertionError("Sprawdzenie deklaracji zmieniło licznik")
available = hasattr(gauge, "reading")
if available or gauge.reads != 1:
    raise AssertionError("Oczekiwano jednej nieudanej próby odczytu")

try:
    getattr(gauge, "signal", None)
except MissingSample:
    if gauge.reads != 2:
        raise AssertionError("Oczekiwano dwóch odczytów")
    print("Odczyt sygnału zgłosił udokumentowany błąd")
else:
    raise AssertionError("Oczekiwano MissingSample")
