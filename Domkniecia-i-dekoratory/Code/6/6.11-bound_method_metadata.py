from functools import wraps
from inspect import signature, unwrap


class Meter:
    def read(self):
        """Podaj zapamiętany odczyt."""
        return 42

    def adjusted(self, offset):
        """Podaj odczyt po korekcie."""
        return self.read() + offset


def no_arguments(action):
    def wrapper():
        return action()

    return wrapper


def traced(action):
    @wraps(action)
    def wrapper(*args, **kwargs):
        return action(*args, **kwargs)

    return wrapper


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O i -OO.")

    meter = Meter()
    read, adjusted = meter.read, meter.adjusted
    plain_read, plain_adjusted = map(no_arguments, (read, adjusted))
    assert plain_read.__name__ == plain_adjusted.__name__ == "wrapper"
    assert plain_read is not plain_adjusted and plain_read() == 42
    wrapped = traced(adjusted)
    outer = traced(wrapped)
    assert outer.__wrapped__ is wrapped
    assert wrapped.__wrapped__ is adjusted and unwrap(outer) is adjusted
    assert wrapped.__name__ == "adjusted" and wrapped.__doc__ == adjusted.__doc__
    assert str(signature(wrapped)) == "(offset)"
    assert str(signature(wrapped, follow_wrapped=False)) == "(*args, **kwargs)"
    assert outer(1) == 43
    broken = wraps(adjusted)(plain_adjusted)
    assert str(signature(broken)) == "(offset)"
    try:
        broken(1)
    except TypeError:
        pass
    else:
        raise AssertionError("metadane nie rozszerzają listy argumentów")
    print("E11–E12 OK")
