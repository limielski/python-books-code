from inspect import getattr_static


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 8.2")


MISSING = object()


class Gauge:
    code = "A"

    def __init__(self):
        self.effects = 0
        self.service_token = "przykładowy token"

    def __dir__(self):
        self.effects += 1
        return ["reading", "service_token"]

    @property
    def reading(self):
        self.effects += 1
        raise RuntimeError("Stanowisko jest niedostępne")


def declared_names(gauge, names):
    return tuple(name for name in names
                 if getattr_static(gauge, name, MISSING) is not MISSING)


gauge = Gauge()
wanted = ("reading", "unknown", "code")
check(declared_names(gauge, wanted) == ("reading", "code"))
check(declared_names(gauge, tuple(reversed(wanted))) == ("code", "reading"))
check(gauge.effects == 0)
print("Zadeklarowane nazwy:", declared_names(gauge, wanted))
