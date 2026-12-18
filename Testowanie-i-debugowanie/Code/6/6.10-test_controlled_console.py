from unittest.mock import patch

import pytest

import measurement_console as console


@pytest.mark.parametrize(
    ("commands", "expected"),
    [
        (["wyjdź", "kalibruj", "wyjdź"],
         ["Najpierw kalibracja", "Skalibrowano", "Zakończono"]),
        (["pobierz", "pobierz", "kalibruj", "wyjdź"],
         ["Pobrano próbkę", "Próbka już pobrana", "Skalibrowano", "Zakończono"]),
    ],
    ids=["gate", "duplicate"],
)
def test_controlled_session(commands, expected):
    inputs = iter(commands)
    prompts, messages = [], []

    def read(prompt):
        prompts.append(prompt)
        return next(inputs)

    result = console.run_console(read=read, emit=messages.append)
    assert messages == expected
    assert prompts == ["Polecenie> "] * len(commands)
    assert next(inputs, None) is None
    assert len(result.samples) == int("pobierz" in commands)


def test_patch_at_lookup_and_restore(monkeypatch):
    make_station, make_sample = console.Station, console.Sample
    stations, samples = [], []

    def station(level):
        result = make_station(level)
        stations.append(result)
        return result

    def sample(name, amount):
        result = make_sample(name, amount)
        samples.append(result)
        return result

    inputs = iter(["pobierz", "pobierz", "kalibruj", "wyjdź"])
    with monkeypatch.context() as scoped:
        scoped.setattr(console, "Station", station)
        scoped.setattr(console, "Sample", sample)
        current = console.run_console(
            read=lambda _: next(inputs), emit=lambda _: None,
        )
        assert len(stations) == len(samples) == 1
        assert current is stations[0] and current.samples[0] is samples[0]

    assert console.Station is make_station and console.Sample is make_sample
    follow_up = iter(["kalibruj", "wyjdź"])
    fresh = console.run_console(
        read=lambda _: next(follow_up), emit=lambda _: None,
    )
    assert fresh is not current and fresh.samples == []


def test_autospec_controls_factory_shape():
    inputs = iter(["kalibruj", "wyjdź"])
    with patch.object(console, "Station", autospec=True) as factory:
        factory.return_value.ready = True
        result = console.run_console(
            read=lambda _: next(inputs), emit=lambda _: None,
        )
    factory.assert_called_once_with(50)
    factory.return_value.calibrate.assert_called_once_with()
    assert result is factory.return_value
