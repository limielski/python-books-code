from inspect import getclosurevars, getsource


UNIT = "V"


def make_reporter(precision):
    def report(value):
        return f"{round(value, precision)} {UNIT}"
    return report


report = make_reporter(1)
variables = getclosurevars(report)
assert variables.nonlocals == {"precision": 1}
assert variables.globals == {"UNIT": "V"}
assert variables.builtins["round"] is round
assert report.__code__.co_freevars == ("precision",)
assert report.__module__ == "__main__"
assert report.__qualname__.endswith("make_reporter.<locals>.report")
assert "def report(value)" in getsource(report)
print("Funkcja:", report.__qualname__)
print("Nazwy środowiska:", sorted(variables.nonlocals), sorted(variables.globals))
try:
    getsource(len)
except TypeError:
    print("Funkcja wbudowana bez źródła Pythona")
else:
    raise AssertionError("Oczekiwano TypeError w CPythonie")
