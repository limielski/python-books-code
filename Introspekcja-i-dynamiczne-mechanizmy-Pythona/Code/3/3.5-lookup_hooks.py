class Station:
    def __init__(self):
        self.code = "A"
        self.trace = []

    def __getattribute__(self, name):
        trace = object.__getattribute__(self, "trace")
        trace.append(name)
        return object.__getattribute__(self, name)

    def __getattr__(self, name):
        if name == "label":
            return f"stacja {self.code}"
        raise AttributeError(name)

    @property
    def reading(self):
        raise AttributeError("brak próbki w getterze")

    @property
    def signal(self):
        raise RuntimeError("awaria połączenia")


station = Station()
trace = vars(station)["trace"]
trace.clear()
label = getattr(station, "label")
if label != "stacja A" or trace != ["label", "code"]:
    raise AssertionError("Niewłaściwa etykieta lub kolejność odczytów")
print("Odczyt nazwy wyliczanej:", trace)

stored = "label" in vars(station)
available = hasattr(station, "reading")
missing = object()
value = getattr(station, "reading", missing)
if stored or available or value is not missing:
    raise AssertionError("Sprawdź nazwę wyliczaną i brak próbki")
try:
    getattr(station, "reading")
except AttributeError as error:
    assert error.args == ("reading",)
else:
    raise AssertionError("Oczekiwano AttributeError")

for probe in (lambda: getattr(station, "signal", missing),
              lambda: hasattr(station, "signal")):
    try:
        probe()
    except RuntimeError as error:
        assert str(error) == "awaria połączenia"
    else:
        raise AssertionError("Oczekiwano RuntimeError")
print("Błędy odczytu przekazane zgodnie z kontraktem")
