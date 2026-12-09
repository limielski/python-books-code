import sys


events = []


def resolve():
    events.append("obliczenie")
    return int


class Reading[Value = str]:
    Unit = str
    sample: Value
    unit: Unit
    count: resolve()

    def label(self):
        return Unit


if sys.version_info >= (3, 14):
    assert events == []
    assert callable(Reading.__annotate__)
else:
    assert events == ["obliczenie"]

annotations = Reading.__annotations__
assert annotations["count"] is int
assert Reading.__annotations__ is annotations
assert events == ["obliczenie"]

parameter, = Reading.__type_params__
assert parameter.__default__ is str
assert annotations["sample"] is parameter
assert annotations["unit"] is str
assert "Value" not in vars(Reading)

try:
    Reading().label()
except NameError:
    print("Ciało metody nie dziedziczy zakresu ciała klasy")
else:
    raise AssertionError("Oczekiwano NameError")
print("Typ domyślny:", parameter.__default__.__name__, "obliczenia:", len(events))
