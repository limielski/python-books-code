from functools import wraps
from inspect import signature


def logged(action):
    @wraps(action)
    def wrapper(*args, **kwargs):
        station = args[0]
        station.events.append("START")
        result = action(*args, **kwargs)
        station.events.append("KONIEC")
        return result

    return wrapper


class Meter:
    def __init__(self, value):
        self.value = value
        self.events = []

    def correct(self, delta, *, lower_bound=0):
        candidate = self.value + delta
        if candidate < lower_bound:
            raise ValueError("wynik poza zakresem")
        self.value = candidate


class LoggedMeter(Meter):
    correct = logged(Meter.correct)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O i -OO.")

    a, b = LoggedMeter(80), LoggedMeter(100)
    method = a.correct
    first = method(-7)
    assert first is None
    assert (a.value, b.value) == (73, 100)
    second = b.correct(delta=-3, lower_bound=50)
    assert second is None
    assert (a.value, b.value) == (73, 97)
    assert a.events == b.events == ["START", "KONIEC"]
    assert method.__self__ is a
    assert method.__func__ is LoggedMeter.correct
    assert method.__func__.__wrapped__ is Meter.correct
    assert str(signature(method)) == "(delta, *, lower_bound=0)"
    expected = "(self, delta, *, lower_bound=0)"
    assert str(signature(LoggedMeter.correct)) == expected
    cases = [
        (TypeError, method),
        (ValueError, lambda: method(-80)),
    ]
    for error_type, call in cases:
        a.events.clear()
        try:
            call()
        except error_type:
            assert a.value == 73 and a.events == ["START"]
        else:
            raise AssertionError("oczekiwano błędu bez zmiany odczytu")
    base = Meter(10)
    base.correct(1)
    assert base.value == 11 and base.events == []
    print("E15–E16 OK")
