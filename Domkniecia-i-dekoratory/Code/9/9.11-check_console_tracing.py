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
    assert next(source, None) is None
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


def check():
    log = []
    logged = trace_calls("laboratorium", output_fn=log.append)(run_console)
    assert logged.__wrapped__ is run_console
    assert "__wrapped__" not in vars(run_console)
    commands = ["zapisz", "?", "kalibruj", "zapisz", "zapisz", "stan", "koniec"]
    ordinary = run_commands(run_console, commands)
    assert log == []
    traced = run_commands(logged, commands)
    first, second = ordinary[3], traced[3]
    assert ordinary[:3] == traced[:3]
    assert ordinary[0] == ["Polecenie> "] * len(commands)
    assert ordinary[1] == commands
    assert ordinary[2] == [
        "Najpierw kalibracja", "Nieznane polecenie", "Skalibrowano",
        "Zapisano pomiar", "Pomiar już zapisano",
        "Gotowość: True, pomiar: 42", "Zakończono",
    ]
    assert first is not second
    assert (first.ready, first.reading) == (second.ready, second.reading) == (True, 42)
    assert log == ["START laboratorium", "KONIEC laboratorium"]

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
    check()
