from inspect import getattr_static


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
assert declared_names(gauge, wanted) == ("reading", "code")
assert declared_names(gauge, tuple(reversed(wanted))) == ("code", "reading")
assert gauge.effects == 0
print("Zadeklarowane nazwy:", declared_names(gauge, wanted))
