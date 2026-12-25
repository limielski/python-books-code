import sys
from inspect import signature


if sys.version_info >= (3, 14):
    from annotationlib import Format

    def report(value: SensorReading):
        return value

    text = signature(report, annotation_format=Format.STRING)
    try:
        signature(report)
    except NameError:
        print("VALUE wymaga zdefiniowanego SensorReading")
    else:
        raise AssertionError("Oczekiwano niezwiązanej nazwy")
else:
    def report(value: "SensorReading"):
        return value

    text = signature(report, eval_str=False)
    try:
        signature(report, eval_str=True)
    except NameError:
        print("eval_str=True wymaga zdefiniowanego SensorReading")
    else:
        raise AssertionError("Oczekiwano niezwiązanej nazwy")

if not (text.parameters["value"].annotation == "SensorReading"):
    raise AssertionError("Nieoczekiwany wynik próby 5.5")
if not (text.bind("dane").arguments == {"value": "dane"}):
    raise AssertionError("Nieoczekiwany wynik próby 5.5")
print("Opis:", text.parameters["value"].annotation)
