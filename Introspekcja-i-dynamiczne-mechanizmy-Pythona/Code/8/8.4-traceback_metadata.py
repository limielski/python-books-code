from traceback import TracebackException


def acquire():
    internal_key = "dane przykładowe"
    raise RuntimeError(f"Błąd sterownika: {internal_key}")


def diagnostic():
    try:
        acquire()
    except RuntimeError as error:
        summary = TracebackException.from_exception(error, capture_locals=False)
        locations = tuple(frame.name for frame in summary.stack)
        return ("odczyt nieudany", locations)
    raise AssertionError("Oczekiwano awarii odczytu")


summary = diagnostic()
if not (summary == ("odczyt nieudany", ("diagnostic", "acquire"))):
    raise AssertionError("Nieoczekiwany wynik próby 8.4")
if not ("dane przykładowe" not in repr(summary)):
    raise AssertionError("Nieoczekiwany wynik próby 8.4")
print(*summary)
