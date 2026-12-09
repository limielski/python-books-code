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
assert isinstance(native, Sensor) and not isinstance(external, Sensor)
assert label(native) == "Próbka: 12 V"
assert label(external) == "Próbka: 9 mV"
print(label(native), label(external))
