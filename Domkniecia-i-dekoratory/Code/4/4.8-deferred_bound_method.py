def run_with_log(action, emit):
    emit("START")
    result = action()
    emit("KONIEC")
    return result


def defer(action, emit):
    def wrapper():
        return run_with_log(action, emit)

    return wrapper


class Station:
    def __init__(self):
        self.calls = 0
        self.values = [42]

    def read(self):
        self.calls += 1
        return self.values


def check():
    north, south = Station(), Station()
    log = []
    read = north.read
    original = read
    read = defer(original, log.append)
    assert read is not original
    assert log == [] and north.calls == 0
    result = read()
    assert result is north.values
    assert log == ["START", "KONIEC"] and north.calls == 1
    direct = original()
    assert direct is result and north.calls == 2
    assert log == ["START", "KONIEC"]
    assert north.read.__func__ is Station.read and north.read.__self__ is north
    assert south.calls == 0

    def needs_argument(raw):
        return raw

    log.clear()
    try:
        defer(needs_argument, log.append)()
    except TypeError:
        assert log == ["START"]
    else:
        raise AssertionError("brak argumentu powinien wywołać błąd")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O i -OO.")

    check()
    print("E07–E08 OK")
