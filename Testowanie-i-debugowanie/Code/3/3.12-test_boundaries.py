import pytest

from sample_store import Sample, Station


@pytest.mark.parametrize(
    ("initial", "delta", "expected"),
    [
        (1, -2, 0), (1, -1, 0), (1, 0, 1),
        (99, 0, 99), (99, 1, 100), (99, 2, 100),
        (50, -7, 43),
    ],
    ids=["below-min", "at-min", "above-min", "below-max", "at-max",
         "above-max", "middle"],
)
def test_level_stays_in_range(initial, delta, expected):
    station = Station(initial)
    station.adjust(delta)
    assert station.level == expected


@pytest.mark.parametrize(
    ("requests", "accepted"),
    [(0, []), (1, [True]), (3, [True, False, False])],
    ids=["empty", "first", "repeated"],
)
def test_station_stores_a_named_sample_once(requests, accepted):
    station = Station()
    unused = Station()
    sample = Sample("K-1", 30)

    assert [station.store(sample) for _ in range(requests)] == accepted
    assert station.samples == ([sample] if requests else [])
    if requests:
        assert station.samples[0] is sample
    assert unused.samples == [] and unused.samples is not station.samples
