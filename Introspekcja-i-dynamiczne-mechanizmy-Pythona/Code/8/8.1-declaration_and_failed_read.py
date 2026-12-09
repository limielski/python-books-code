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
assert getattr_static(gauge, "reading") is vars(Gauge)["reading"]
assert gauge.reads == 0
assert not hasattr(gauge, "reading")
assert gauge.reads == 1

try:
    getattr(gauge, "signal", None)
except MissingSample:
    assert gauge.reads == 2
    print("Odczyt sygnału zgłosił udokumentowany błąd")
else:
    raise AssertionError("Oczekiwano MissingSample")
