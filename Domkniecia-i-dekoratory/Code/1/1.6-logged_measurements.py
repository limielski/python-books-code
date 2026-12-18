def run_with_log(action, label, emit):
    emit(f"START {label}")
    result = action()
    emit(f"KONIEC {label}")
    return result


class Station:
    def __init__(self):
        self.readings = [18, 20]
        self.calls = 0

    def all_readings(self):
        self.calls += 1
        return self.readings

    def title(self):
        self.calls += 1
        return "Temperatura"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O i -OO.")

    station = Station()
    routine = station.all_readings
    assert station.calls == 0
    log = []
    log.append("START dane")
    readings = routine()
    assert station.calls == 1
    log.append("KONIEC dane")
    assert readings is station.readings
    log.clear()
    again = run_with_log(routine, "dane", log.append)
    assert again is readings and station.calls == 2
    title = run_with_log(station.title, "tytuł", log.append)
    assert title == "Temperatura"
    assert log == ["START dane", "KONIEC dane", "START tytuł", "KONIEC tytuł"]
    assert station.calls == 3 and readings == [18, 20]

    failure = ValueError("brak odczytu")

    def broken():
        raise failure

    log.clear()
    result = run_with_log(lambda: None, "kontrola", log.append)
    assert result is None
    assert log == ["START kontrola", "KONIEC kontrola"]
    log.clear()
    try:
        run_with_log(broken, "dane", log.append)
    except ValueError as error:
        assert error is failure
    else:
        raise AssertionError("oczekiwano wyjątku")
    assert log == ["START dane"]
    print("E01–E02 OK")
