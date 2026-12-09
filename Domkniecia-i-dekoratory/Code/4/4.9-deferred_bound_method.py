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


if __name__ == "__main__":
    north, south = Station(), Station()
    log = []
    original = north.read
    read = defer(original, log.append)
    assert log == [] and north.calls == 0
    assert read() is north.values
    assert log == ["START", "KONIEC"] and north.calls == 1
    assert original() is north.values and north.calls == 2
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
    print("E07–E08 OK")
