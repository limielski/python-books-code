from types import SimpleNamespace


MISSING = object()
station = SimpleNamespace(note=None, attempts=0, ready=False, code="")

assert getattr(station, "note", MISSING) is None
assert getattr(station, "operator", MISSING) is MISSING
assert getattr(station, "attempts", MISSING) == 0
assert getattr(station, "ready", MISSING) is False
assert getattr(station, "code", MISSING) == ""

for name in ("note", "operator", "attempts", "ready", "code"):
    value = getattr(station, name, MISSING)
    print(name, "brak odczytu" if value is MISSING else repr(value))
