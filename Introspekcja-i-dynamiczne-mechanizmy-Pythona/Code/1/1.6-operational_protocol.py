def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 1.6")


class Sensor:
    def report(self):
        return "12 V"


class ExternalAdapter:
    def report(self):
        return "9 mV"


def label(source):
    return f"Próbka: {source.report()}"


native = Sensor()
external = ExternalAdapter()
check(isinstance(native, Sensor) and not isinstance(external, Sensor))
check(label(native) == "Próbka: 12 V")
check(label(external) == "Próbka: 9 mV")
print(label(native), label(external))
