from measurement_console import run_console
from tracing import trace_calls


def run_commands(action, commands):
    source = iter(commands)
    prompts, consumed, screen = [], [], []

    def next_command(prompt):
        prompts.append(prompt)
        command = next(source)
        consumed.append(command)
        return command

    result = action(input_fn=next_command, output_fn=screen.append)
    unused = list(source)
    assert unused == []
    return prompts, consumed, screen, result


def check_sink(fails_at):
    calls = []

    def sink(message):
        if message.startswith(fails_at):
            raise OSError("zapis logu")

    @trace_calls("akcja", output_fn=sink)
    def action():
        calls.append("wykonano")

    try:
        action()
    except OSError:
        assert calls == ([] if fails_at == "START" else ["wykonano"])
    else:
        raise AssertionError("oczekiwano awarii odbiorcy logu")


def check_identity():
    log = []
    marker = []

    def read():
        return marker

    traced = trace_calls("próba", output_fn=log.append)(read)
    result = traced()
    assert result is marker
    assert log == ["START próba", "KONIEC próba"]


def check_session(commands, screen, state):
    log = []
    logged = trace_calls("laboratorium", output_fn=log.append)(run_console)
    assert logged.__wrapped__ is run_console
    assert "__wrapped__" not in vars(run_console)
    ordinary = run_commands(run_console, commands)
    assert log == []
    traced = run_commands(logged, commands)
    assert ordinary[:3] == traced[:3]
    assert ordinary[0] == ["Polecenie> "] * len(commands)
    assert ordinary[1] == commands
    assert ordinary[2] == screen
    first, second = ordinary[3], traced[3]
    assert first is not second
    assert (first.ready, first.reading) == state
    assert (second.ready, second.reading) == state
    assert log == ["START laboratorium", "KONIEC laboratorium"]


def check():
    check_identity()
    check_session(
        ["zapisz", "?", "kalibruj", "zapisz", "zapisz", "stan", "koniec"],
        [
            "Najpierw kalibracja", "Nieznane polecenie", "Skalibrowano",
            "Zapisano pomiar", "Pomiar już zapisano",
            "Gotowość: True, pomiar: 42", "Zakończono",
        ],
        (True, 42),
    )
    check_session(
        ["kalibruj", "stan", "koniec"],
        ["Skalibrowano", "Gotowość: True, pomiar: None", "Zakończono"],
        (True, None),
    )

    log = []
    logged = trace_calls("laboratorium", output_fn=log.append)(run_console)
    try:
        run_commands(logged, ["kalibruj", "stan"])
    except StopIteration:
        assert log == ["START laboratorium"]
    else:
        raise AssertionError("oczekiwano końca danych")

    interrupted = OSError("wejście niedostępne")

    def fail(_prompt):
        raise interrupted

    log.clear()
    try:
        logged(input_fn=fail, output_fn=lambda _: None)
    except OSError as error:
        assert error is interrupted and log == ["START laboratorium"]
    else:
        raise AssertionError("oczekiwano wyjątku wejścia")

    check_sink("START")
    check_sink("KONIEC")
    print("E18 OK")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O i -OO.")

    check()
