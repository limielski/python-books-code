from types import SimpleNamespace


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 3.3")


MISSING = object()
station = SimpleNamespace(note=None, attempts=0, ready=False, code="")

check(getattr(station, "note", MISSING) is None)
check(getattr(station, "operator", MISSING) is MISSING)
check(getattr(station, "attempts", MISSING) == 0)
check(getattr(station, "ready", MISSING) is False)
check(getattr(station, "code", MISSING) == "")

for name in ("note", "operator", "attempts", "ready", "code"):
    value = getattr(station, name, MISSING)
    print(name, "brak odczytu" if value is MISSING else repr(value))
