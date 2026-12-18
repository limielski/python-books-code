def around(label, events):
    def decorate(action):
        def wrapper():
            events.append(f"START {label}")
            result = action()
            events.append(f"KONIEC {label}")
            return result

        return wrapper

    return decorate


def compare(*, fail=False):
    events = []
    reading = [42]
    error = ValueError("błąd odczytu")

    def read():
        events.append("odczyt")
        if fail:
            raise error
        return reading

    log = around("log", events)
    mode = around("tryb", events)
    manual = log(mode(read))

    @log
    @mode
    def decorated():
        return read()

    @mode
    @log
    def reversed_order():
        return read()

    assert events == []
    cases = [
        (manual, "log", "tryb"),
        (decorated, "log", "tryb"),
        (reversed_order, "tryb", "log"),
    ]
    for action, outer, inner in cases:
        events.clear()
        expected = [f"START {outer}", f"START {inner}", "odczyt"]
        try:
            result = action()
        except ValueError as caught:
            assert fail and caught is error
        else:
            assert not fail and result is reading
            expected.extend([f"KONIEC {inner}", f"KONIEC {outer}"])
        assert events == expected


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O i -OO.")

    compare()
    compare(fail=True)
    print("E09–E10 OK")
