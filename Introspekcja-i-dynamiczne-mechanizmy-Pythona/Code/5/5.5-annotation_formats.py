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

assert text.parameters["value"].annotation == "SensorReading"
assert text.bind("dane").arguments == {"value": "dane"}
print("Opis:", text.parameters["value"].annotation)
