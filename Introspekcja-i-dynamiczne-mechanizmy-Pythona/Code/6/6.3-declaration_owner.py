from inspect import getattr_static


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 6.3")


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
check(owner_of(Relay, "report") is Relay)
check(owner_of(Relay, "reading") is Sensor)
check(getattr_static(relay, "reading") is vars(Sensor)["reading"])
check(owner_of(Relay, "unknown") is None)
relay.report = "migawka"
check(relay.report == "migawka")
check(owner_of(Relay, "report") is Relay)
check("report" not in vars(Sensor()) and Sensor().reading == 12)
print("Deklaracja:", owner_of(Relay, "report").__name__)
print("Odczyt po przesłonięciu:", relay.report)
