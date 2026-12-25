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
if effects:
    raise AssertionError("Inspektor wykonał kod obcego obiektu")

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
    if names != ["code", "reading", "unit", "report"]:
        raise AssertionError("Inna kolejność lub liczba sprawdzeń")

again = describe(relay)
if actual != expected or again != expected or relay.reads != 0:
    raise AssertionError("Opis powinien być powtarzalny i nie pobierać próbki")
if "service_token" in repr(actual) or "dane tylko do serwisu" in repr(actual):
    raise AssertionError("Raport zawiera prywatne dane")
measurement = read(relay)
if measurement != 12 or relay.reads != 1:
    raise AssertionError("Oczekiwano jednego pomiaru o wartości 12")

compact = CompactSensor("C")
compact_report = describe(compact)
expected = Report("CompactSensor", ("code", "reading", "unit"), ("report",))
if compact_report != expected or hasattr(compact, "__dict__"):
    raise AssertionError("Sprawdź opis urządzenia ze slotami")
try:
    read(compact)
except AttributeError:
    pass
else:
    raise AssertionError("Nieustawiony slot nadal nie ma wartości")
compact.reading = None
value = read(compact)
if value is not None or describe(compact) != compact_report:
    raise AssertionError("Ustawienie None nie zmienia deklaracji slotu")

sensor = Sensor("A", 8)
sensor.code = object()
for shadow in ("przesłonięcie", lambda x: x, Sensor.report):
    sensor.report = shadow
    report = describe(sensor)
    if report.methods or "code" not in report.fields:
        raise AssertionError("Wpis instancji nie jest metodą klasy")
del sensor.report
if describe(sensor).methods != ("report",) or sensor.reads != 0:
    raise AssertionError("Metoda powinna znów pochodzić z klasy")
print("Kontrole przejścia, granicy wejścia, prywatności i slotów: OK")
