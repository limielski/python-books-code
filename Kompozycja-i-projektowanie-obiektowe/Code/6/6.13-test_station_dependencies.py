from unittest.mock import Mock

import pytest

from sample_storage import Sample, SampleStore
from station_dependencies import Station, build_station


class EmptyIsFalse(SampleStore):
    def __bool__(self):
        return bool(self.snapshot())


def test_existing_empty_store_never_triggers_default_factory():
    empty = EmptyIsFalse()
    assert not empty
    factory = Mock(return_value=SampleStore())

    station = build_station(store=empty, make_store=factory)

    assert station.store is empty
    station.register(Sample("K-1", 42))
    assert station.report() == ("K-1",)
    factory.assert_not_called()


def test_factory_runs_once_when_needed():
    default = SampleStore()
    factory = Mock(return_value=default)
    station = build_station(make_store=factory)
    station.register(Sample("K-1", 42))
    factory.assert_called_once_with()
    assert station.store is default


def test_receivers_can_be_new_disabled_or_explicitly_shared():
    first = build_station()
    second = build_station()
    disabled = build_station(receiver=None)
    shared = []
    left, right = build_station(receiver=shared), build_station(receiver=shared)

    first.register(Sample("A", 40))
    disabled.register(Sample("B", 41))
    left.register(Sample("C", 42))

    assert first.receiver == ["A"] and second.receiver == []
    assert first.receiver is not second.receiver
    assert first.store is not second.store
    assert disabled.receiver is None and disabled.report() == ("B",)
    assert left.receiver is right.receiver is shared and right.receiver == ["C"]


def test_two_stations_may_share_the_same_store_without_sharing_logs():
    store = SampleStore()
    first, second = Station(store=store), Station(store=store)
    first.register(Sample("K-1", 42))
    assert second.report() == ("K-1",)
    assert second.receiver == []
    with pytest.raises(TypeError, match="wymaga magazynu"):
        Station(store=None)


def test_report_preserves_the_order_of_all_entries():
    station = build_station(receiver=None)
    station.register(Sample("B", 40))
    station.register(Sample("A", 43))
    assert station.report() == ("B", "A")
    assert station.receiver is None
