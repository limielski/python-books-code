class Legacy:
    @classmethod
    @property
    def unit(cls):
        return "V"


try:
    Legacy.unit()
except TypeError:
    print("Złożony deskryptor nie dostarcza metody")
else:
    raise AssertionError("Wspierane wersje nie łączą tych deskryptorów")


class Gauge:
    _unit = "mV"

    @classmethod
    def unit(cls):
        return cls._unit

    @property
    def label(self):
        return self.unit()


unit = Gauge.unit()
label = Gauge().label
assert unit == label == "mV"
assert vars(Gauge)["label"].__name__ == "label"
print(unit)
