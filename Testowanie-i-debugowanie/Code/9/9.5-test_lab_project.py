import logging
import unittest

import pytest

from measurement_console import with_log
from refactored_console import run_console
from sample_store import Sample, Station


@pytest.fixture
def prepared():
    station = Station(50)
    return station, Sample("K-1", 30)


def test_sample_application_changes_level_once(prepared):
    station, sample = prepared
    station.store(sample)
    foreign = Sample("K-1", 30)
    assert foreign == sample and foreign is not sample

    with pytest.raises(ValueError, match="^Obca próbka$"):
        station.apply(foreign)
    assert station.level == 50
    assert len(station.samples) == 1
    assert station.samples[0] is sample

    station.apply(sample)

    assert station.level == 80
    assert station.samples == []
    with pytest.raises(ValueError, match="^Obca próbka$"):
        station.apply(sample)
    assert station.level == 80 and station.samples == []


def run(action, commands, diagnostics):
    source = iter(commands)
    prompts, consumed = [], []

    def read(prompt):
        prompts.append(prompt)
        command = next(source)
        consumed.append(command)
        return command

    result = action(read=read, diagnostics=diagnostics)
    assert next(source, None) is None
    return prompts, consumed, result


@pytest.mark.parametrize(
    "diagnostics", [False, True], ids=["quiet", "diagnostic"],
)
@pytest.mark.parametrize(
    ("commands", "expected", "samples"),
    [
        (
            ["wyjdź", "?", "pobierz", "pobierz", "stan", "kalibruj", "wyjdź"],
            "Najpierw kalibracja\nNieznane polecenie\nPobrano próbkę\n"
            "Próbka już pobrana\nPoziom: 50, próbki: 1\n"
            "Skalibrowano\nZakończono\n",
            [Sample("K-1", 30)],
        ),
        (
            ["kalibruj", "stan", "wyjdź"],
            "Skalibrowano\nPoziom: 50, próbki: 0\nZakończono\n",
            [],
        ),
    ],
    ids=["sample", "empty"],
)
def test_console_contract(commands, expected, samples, diagnostics, capsys):
    log = []
    logged = with_log(run_console, write_log=log.append)
    prompts, consumed, ordinary = run(run_console, commands, diagnostics)
    first = capsys.readouterr()
    assert log == []
    p2, c2, traced = run(logged, commands, diagnostics)
    second = capsys.readouterr()

    diagnostic = "diagnostyka: gotowość potwierdzona\n" if diagnostics else ""
    assert prompts == p2 == ["Polecenie> "] * len(commands)
    assert consumed == c2 == commands
    assert first.out == second.out == expected
    assert first.err == second.err == diagnostic
    assert ordinary.ready is traced.ready is True
    assert ordinary.level == traced.level == 50
    assert ordinary is not traced and ordinary.samples is not traced.samples
    assert ordinary.samples == traced.samples == samples
    if samples:
        assert ordinary.samples[0] is not traced.samples[0]
    assert log == ["START", "KONIEC"]
    assert logged.__wrapped__ is run_console


def test_logged_call_returns_the_original_object():
    marker = []
    log = []

    def read():
        return marker

    logged = with_log(read, write_log=log.append)
    result = logged()
    assert result is marker
    assert log == ["START", "KONIEC"]


class LogContract(unittest.TestCase):
    def test_log_records_have_the_expected_level_and_text(self):
        logger = logging.getLogger("lab")
        with self.assertLogs(logger, level="INFO") as captured:
            logger.info("Próbka gotowa")
        self.assertEqual(len(captured.records), 1)
        record = captured.records[0]
        self.assertEqual(record.levelname, "INFO")
        formatter = logging.Formatter("%(levelname)s | %(message)s")
        self.assertEqual(formatter.format(record), "INFO | Próbka gotowa")
