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

    results = [station.store(sample) for _ in range(requests)]
    assert results == accepted
    assert station.samples == ([sample] if requests else [])
    if requests:
        assert station.samples[0] is sample
    assert unused.samples == [] and unused.samples is not station.samples


def test_store_uses_name_and_preserves_order():
    station = Station()
    first = Sample("K-1", 30)
    second = Sample("K-2", 30)

    added_first = station.store(first)
    added_second = station.store(second)
    same_data = station.store(Sample("K-1", 30))
    other_amount = station.store(Sample("K-1", 10))

    assert added_first is True
    assert added_second is True
    assert same_data is False
    assert other_amount is False
    assert len(station.samples) == 2
    assert station.samples[0] is first
    assert station.samples[1] is second
