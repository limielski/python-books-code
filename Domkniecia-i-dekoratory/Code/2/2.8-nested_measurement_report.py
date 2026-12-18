heading = "Moduł"


def prepare_report(read, heading="Laboratorium"):
    def header():
        return heading

    def render(number, value):
        heading = "Pomiar"
        return f"{heading} {number}: {value}"

    values = read()
    rows = [header()]
    rows.extend(render(i, value) for i, value in enumerate(values, 1))
    return "\n".join(rows)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O i -OO.")

    data = [42]
    calls = []

    def read():
        calls.append("odczyt")
        return data

    assert prepare_report(read) == "Laboratorium\nPomiar 1: 42"
    data[:] = [43, 44]
    assert prepare_report(read) == "Laboratorium\nPomiar 1: 43\nPomiar 2: 44"
    data.clear()
    assert prepare_report(read) == "Laboratorium"
    assert calls == ["odczyt"] * 3 and heading == "Moduł"
    assert "header" not in globals() and "render" not in globals()

    failure = OSError("źródło niedostępne")

    def broken():
        raise failure

    try:
        prepare_report(broken)
    except OSError as error:
        assert error is failure
    else:
        raise AssertionError("oczekiwano błędu źródła")

    def early_read():
        result = len(values)
        values = []
        return result

    try:
        early_read()
    except UnboundLocalError:
        pass
    else:
        raise AssertionError("odczyt przed przypisaniem powinien zawieść")
    print("E03–E04 OK")
