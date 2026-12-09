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

    station.apply(sample)

    assert station.level == 80
    assert station.samples == []
    with pytest.raises(ValueError, match="Obca próbka"):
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


@pytest.mark.parametrize("commands", [
    ["wyjdź", "?", "pobierz", "pobierz", "stan", "kalibruj", "wyjdź"],
    ["kalibruj", "stan", "wyjdź"],
], ids=["sample", "empty"])
def test_plain_and_logged_session_preserve_the_console_contract(commands, capsys):
    log = []
    logged = with_log(run_console, write_log=log.append)
    prompts, consumed, ordinary = run(run_console, commands, False)
    first = capsys.readouterr()
    assert log == []
    p2, c2, traced = run(logged, commands, True)
    second = capsys.readouterr()

    assert prompts == p2 == ["Polecenie> "] * len(commands)
    assert consumed == c2 == commands
    assert first.out == second.out and first.out.endswith("Zakończono\n")
    assert first.err == ""
    assert second.err == "diagnostyka: gotowość potwierdzona\n"
    assert (ordinary.ready, ordinary.level) == (traced.ready, traced.level) == (True, 50)
    assert ordinary is not traced and ordinary.samples is not traced.samples
    assert ordinary.samples == traced.samples
    if "pobierz" in commands:
        assert len(ordinary.samples) == 1
        assert ordinary.samples[0] is not traced.samples[0]
    else:
        assert ordinary.samples == []
    assert log == ["START", "KONIEC"] and logged.__wrapped__ is run_console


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
