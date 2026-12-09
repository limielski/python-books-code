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
    station = Station()
    routine = station.all_readings
    log = []
    log.append("START dane")
    readings = routine()
    log.append("KONIEC dane")
    assert readings is station.readings
    log.clear()
    assert run_with_log(routine, "dane", log.append) is readings
    assert run_with_log(station.title, "tytuł", log.append) == "Temperatura"
    assert log == ["START dane", "KONIEC dane", "START tytuł", "KONIEC tytuł"]
    assert station.calls == 3 and readings == [18, 20]

    failure = ValueError("brak odczytu")

    def broken():
        raise failure

    log.clear()
    assert run_with_log(lambda: None, "kontrola", log.append) is None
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
