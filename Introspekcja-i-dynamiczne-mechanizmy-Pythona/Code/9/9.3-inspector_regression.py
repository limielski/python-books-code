import runpy
from pathlib import Path
from unittest.mock import patch


scope = runpy.run_path(str(Path(__file__).with_name("9.2-sensor_inspector.py")))
Report = scope["Report"]
Sensor = scope["Sensor"]
Relay = scope["Relay"]
CompactSensor = scope["CompactSensor"]
describe = scope["describe_sensor"]
read = scope["read_measurement"]
effects = []


class UnexpectedMeta(type):
    def __eq__(cls, other):
        effects.append("porównanie klas")
        return True


class Unknown(metaclass=UnexpectedMeta):
    def __getattribute__(self, name):
        effects.append("odczyt instancji")
        raise AssertionError(name)

    def __dir__(self):
        effects.append("wyliczenie nazw")
        raise AssertionError("dir")


class FurtherRelay(Relay):
    pass


for rejected in (Unknown(), FurtherRelay("Z", 5)):
    for operation in (describe, read):
        try:
            operation(rejected)
        except TypeError:
            pass
        else:
            raise AssertionError("Obcy typ powinien zostać odrzucony")
assert effects == []

relay = Relay("B", 12)
relay.service_token = "dane tylko do serwisu"
expected = Report("Relay", ("code", "reading", "unit"), ("report",))
with patch.dict(describe.__globals__):
    names = []
    lookup = describe.__globals__["getattr_static"]

    def recorded_lookup(obj, name, default):
        names.append(name)
        return lookup(obj, name, default)

    describe.__globals__["getattr_static"] = recorded_lookup
    actual = describe(relay)
    assert names == ["code", "reading", "unit", "report"]

assert actual == describe(relay) == expected
assert relay.reads == 0
assert "service_token" not in repr(actual)
assert "dane tylko do serwisu" not in repr(actual)
assert read(relay) == 12 and relay.reads == 1

compact = CompactSensor("C")
compact_report = describe(compact)
assert compact_report == Report("CompactSensor", ("code", "reading", "unit"), ("report",))
assert not hasattr(compact, "__dict__")
try:
    read(compact)
except AttributeError:
    pass
else:
    raise AssertionError("Nieustawiony slot nadal nie ma wartości")
compact.reading = None
assert read(compact) is None and describe(compact) == compact_report

sensor = Sensor("A", 8)
sensor.report = "przesłonięcie"
assert describe(sensor).methods == ()
print("Kontrole przejścia, granicy wejścia, prywatności i slotów: OK")
