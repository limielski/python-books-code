from functools import wraps


def announcements(channel, repetitions=1, *, emit):
    if not isinstance(channel, str) or not channel.strip():
        raise ValueError("kanał musi być niepustym napisem")
    if type(repetitions) is not int or not 1 <= repetitions <= 3:
        raise ValueError("liczba zapowiedzi musi należeć do 1–3")

    def decorate(action):
        @wraps(action)
        def wrapper():
            for _ in range(repetitions):
                emit(channel)
            return action()

        return wrapper

    return decorate


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O i -OO.")

    log, calls, readings = [], [], [42]

    def read():
        calls.append("odczyt")
        return readings

    def reset():
        calls.append("reset")

    one = announcements("MIERNIK", emit=log.append)
    twice = announcements("ZESTAW", 2, emit=log.append)
    first, second = one(read), twice(read)
    assert log == calls == []
    assert first() is second() is readings
    assert twice(reset)() is None
    assert first() is readings
    assert calls == ["odczyt", "odczyt", "reset", "odczyt"]
    assert log == ["MIERNIK", "ZESTAW", "ZESTAW", "ZESTAW", "ZESTAW", "MIERNIK"]
    for channel, repetitions in [("", 1), ("X", True), ("X", 0), ("X", 4)]:
        try:
            announcements(channel, repetitions, emit=log.append)
        except ValueError:
            pass
        else:
            raise AssertionError("niepoprawna konfiguracja")
    assert len(log) == 6 and len(calls) == 4
    failure = OSError("odczyt niedostępny")

    def broken():
        calls.append("awaria")
        raise failure

    log.clear()
    try:
        twice(broken)()
    except OSError as error:
        assert error is failure
        assert log == ["ZESTAW", "ZESTAW"] and calls.count("awaria") == 1
    else:
        raise AssertionError("oczekiwano wyjątku akcji")
    print("E13–E14 OK")
