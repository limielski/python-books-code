import pytest

from sample_store import Sample, Station


@pytest.mark.parametrize(
    "value", ["100", True, 3.5], ids=["text", "bool", "float"],
)
def test_level_rejects_non_integer(value):
    with pytest.raises(TypeError, match="liczbą całkowitą") as caught:
        Station(value)
    assert caught.type is TypeError


@pytest.mark.parametrize("value", [-1, 101], ids=["below", "above"])
def test_level_rejects_integer_outside_range(value):
    with pytest.raises(ValueError, match="Poziom poza zakresem"):
        Station(value)


@pytest.mark.parametrize("value", [0, 100])
def test_level_accepts_boundary(value):
    assert Station(value).level == value


def test_rejected_adjustment_keeps_the_level():
    station = Station(60)
    with pytest.raises(TypeError, match="Korekta"):
        station.adjust(True)
    assert station.level == 60


def test_replenishment_increases_level_up_to_the_limit():
    station = Station(60)
    station.replenish(10)
    assert station.level == 70
    station.replenish(50)
    assert station.level == 100


def test_negative_replenishment_cannot_change_the_level():
    station = Station(60)
    with pytest.raises(ValueError, match="Ilość nie może być ujemna"):
        station.replenish(-2)
    assert station.level == 60


def test_equal_foreign_sample_cannot_change_station():
    station = Station(60)
    owned = Sample("K-1", 30)
    foreign = Sample("K-1", 30)
    station.store(owned)
    assert owned == foreign and owned is not foreign

    with pytest.raises(ValueError, match="^Obca próbka$"):
        station.apply(foreign)

    assert station.level == 60
    assert len(station.samples) == 1
    assert station.samples[0] is owned
