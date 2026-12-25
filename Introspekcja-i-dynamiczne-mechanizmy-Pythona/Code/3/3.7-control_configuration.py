def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 3.7")


class Settings:
    __slots__ = ("_threshold", "note")

    def __init__(self):
        self._threshold = 12

    @property
    def threshold(self):
        return self._threshold

    @threshold.setter
    def threshold(self, value):
        if type(value) is not int or value < 0:
            raise ValueError("Próg musi być nieujemną liczbą całkowitą")
        self._threshold = value


WRITABLE = frozenset({"note", "threshold"})
DELETABLE = frozenset({"note"})
MISSING = object()


def set_field(settings, name, value):
    if name not in WRITABLE:
        raise ValueError(f"Pole niedostępne do zapisu: {name}")
    setattr(settings, name, value)


def delete_field(settings, name):
    if name not in DELETABLE:
        raise ValueError(f"Pole niedostępne do usunięcia: {name}")
    delattr(settings, name)


settings = Settings()
set_field(settings, "threshold", 8)
check(settings.threshold == 8)

for name, value in (("_threshold", 0), ("threshold", -1)):
    try:
        set_field(settings, name, value)
    except ValueError as error:
        print(error)
    else:
        raise AssertionError("Oczekiwano ValueError")
    check(settings.threshold == 8)

check(getattr(settings, "note", MISSING) is MISSING)
set_field(settings, "note", None)
check(getattr(settings, "note", MISSING) is None)
set_field(settings, "note", "do kontroli")
check(settings.note == "do kontroli")
delete_field(settings, "note")
check(getattr(settings, "note", MISSING) is MISSING)

try:
    delete_field(settings, "note")
except AttributeError:
    print("Druga próba usunięcia: brak ustawionej notatki")
else:
    raise AssertionError("Oczekiwano AttributeError")

try:
    delete_field(settings, "threshold")
except ValueError:
    check(settings.threshold == 8)
else:
    raise AssertionError("Oczekiwano ValueError")

try:
    setattr(settings, "mode", "laboratoryjny")
except AttributeError:
    print("Sloty nie przewidują atrybutu mode")
else:
    raise AssertionError("Oczekiwano AttributeError")


class Panel:
    mode = "standby"


panel = Panel()
setattr(panel, "mode", "active")
delattr(panel, "mode")
check(panel.mode == "standby")
print("Widoczny ponownie tryb klasy:", panel.mode)
