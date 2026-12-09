import logging

import pytest

from sample_store import Sample, Station

logger = logging.getLogger(__name__)


@pytest.fixture
def station():
    return Station()


@pytest.fixture
def loaded_station(station):
    station.adjust(-50)
    sample = Sample("K-1", 30)
    station.store(sample)
    return station, sample


@pytest.fixture
def journal(tmp_path):
    with (tmp_path / "session.log").open("w+", encoding="utf-8") as file:
        yield file
    assert file.closed


def test_adjustment_has_no_side_effect_on_another_station(station):
    station.adjust(-50)
    assert station.level == 50
    assert Station().level == 100


def test_fixture_starts_clean(station):
    assert station.level == 100
    assert station.samples == []


@pytest.mark.parametrize("level", [50, 80], ids=["no-overflow", "capped"])
def test_owned_sample_is_consumed(loaded_station, level):
    station, sample = loaded_station
    station.adjust(level - 50)

    station.apply(sample)

    assert station.level == {50: 80, 80: 100}[level]
    assert station.samples == []


def test_a_second_fixture_request_reuses_the_object_in_the_same_test(
    station, loaded_station
):
    assert loaded_station[0] is station


def test_file_screen_and_log_are_separate(journal, capsys, caplog):
    with caplog.at_level(logging.INFO, logger=__name__):
        logger.info("Przygotowano próbkę")
        print("Pomiar gotowy")
        journal.write("K-1\n")

    assert capsys.readouterr().out == "Pomiar gotowy\n"
    assert caplog.messages == ["Przygotowano próbkę"]
    journal.seek(0)
    assert journal.read() == "K-1\n"
