from inspect import getclosurevars, getsource


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 6.4")


UNIT = "V"


def make_reporter(precision):
    def report(value):
        return f"{round(value, precision)} {UNIT}"
    return report


report = make_reporter(1)
variables = getclosurevars(report)
check(variables.nonlocals == {"precision": 1})
check(variables.globals == {"UNIT": "V"})
check(variables.builtins["round"] is round)
check(report.__code__.co_freevars == ("precision",))
check(report.__module__ == "__main__")
check(report.__qualname__.endswith("make_reporter.<locals>.report"))
check("def report(value)" in getsource(report))
print("Funkcja:", report.__qualname__)
print("Nazwy środowiska:", sorted(variables.nonlocals), sorted(variables.globals))
try:
    getsource(len)
except TypeError:
    print("Funkcja wbudowana bez źródła Pythona")
else:
    raise AssertionError("Oczekiwano TypeError w CPythonie")
