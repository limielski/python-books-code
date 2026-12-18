import pytest

import measurement_console
import refactored_console


@pytest.fixture(
    params=[measurement_console, refactored_console],
    ids=["before", "after"],
)
def console(request):
    return request.param


@pytest.mark.parametrize("status", [False, True], ids=["no-status", "status"])
@pytest.mark.parametrize(
    "diagnostics", [False, True], ids=["quiet", "diagnostics"],
)
def test_console_contract(console, status, diagnostics, capsys, monkeypatch):
    commands = [
        "  wyjdź ", "  ? ", "pobierz", "pobierz", "stan", "kalibruj", "wyjdź",
    ]
    prompts, samples, screen = [], [], []
    factory = console.Sample
    source = iter(commands)

    def sample(name, amount):
        instance = factory(name, amount)
        samples.append(instance)
        return instance

    def read(prompt):
        prompts.append(prompt)
        return next(source)

    monkeypatch.setattr(console, "Sample", sample)
    station = console.run_console(
        read=read, emit=screen.append, status=status, diagnostics=diagnostics
    )
    streams = capsys.readouterr()
    assert prompts == ["Polecenie> "] * len(commands)
    assert next(source, None) is None
    critical = {"Najpierw kalibracja", "Nieznane polecenie", "Pobrano próbkę",
                "Próbka już pobrana", "Skalibrowano", "Zakończono"}
    assert [line for line in screen if line in critical] == [
        "Najpierw kalibracja", "Nieznane polecenie", "Pobrano próbkę",
        "Próbka już pobrana", "Skalibrowano", "Zakończono",
    ]
    expected = "Poziom: 50, próbki: 1" if status else "Status wyłączony"
    assert screen[4] == expected
    assert station.ready and station.level == 50
    assert len(samples) == len(station.samples) == 1
    assert station.samples[0] is samples[0]
    assert streams.out == ""
    diagnostic = "diagnostyka: gotowość potwierdzona\n" if diagnostics else ""
    assert streams.err == diagnostic
