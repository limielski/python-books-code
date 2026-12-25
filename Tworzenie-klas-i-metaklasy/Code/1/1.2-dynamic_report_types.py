class Report:
    unit = "V"

    def __init__(self):
        self.samples = []


def describe(self):
    return f"{self.unit}: {len(self.samples)}"


namespace = {"__module__": __name__, "unit": "mV", "describe": describe}
First = type("Readout", (Report,), namespace)
Second = type("Readout", (Report,), {**namespace, "unit": "A"})
namespace["unit"] = "kV"

a, b = First(), Second()
a.samples.append(12)
assert First.__name__ == Second.__name__ == "Readout"
assert First is not Second and First.__module__ == __name__
assert First.__qualname__ == "Readout"
assert First.__bases__ == (Report,)
assert First.__mro__ == (First, Report, object)
assert Report.unit == "V" and b.samples == []
before = a.describe(), b.describe()
assert before == ("mV: 1", "A: 0")

view = vars(First)
First.unit = "µV"
assert view["unit"] == "µV" and namespace["unit"] == "kV"
print(a.describe(), b.describe(), Report.unit)
