from inspect import getattr_static


class Sensor:
    @property
    def reading(self):
        return 12

    def report(self):
        return "czujnik"


class Relay(Sensor):
    def report(self):
        return "przekaźnik"


def owner_of(cls, name):
    return next((base for base in cls.__mro__ if name in vars(base)), None)


relay = Relay()
assert owner_of(Relay, "report") is Relay
assert owner_of(Relay, "reading") is Sensor
assert getattr_static(relay, "reading") is vars(Sensor)["reading"]
assert owner_of(Relay, "unknown") is None
relay.report = "migawka"
assert relay.report == "migawka"
assert owner_of(Relay, "report") is Relay
assert "report" not in vars(Sensor()) and Sensor().reading == 12
print("Deklaracja:", owner_of(Relay, "report").__name__)
print("Odczyt po przesłonięciu:", relay.report)
