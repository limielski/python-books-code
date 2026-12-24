import sys

trace = []


def declared_type():
    trace.append("typ")
    return int


class Record:
    count: declared_type()


before = trace.copy()
first = Record.__annotations__
after_first = trace.copy()
second = Record.__annotations__
expected = [] if sys.version_info >= (3, 14) else ["typ"]
if before != expected or after_first != ["typ"] or trace != ["typ"]:
    raise RuntimeError("Nieoczekiwana chwila obliczenia typu")
if first != {"count": int} or second != first:
    raise RuntimeError("Niezgodne adnotacje")
print("OK")
