import pytest

from processing_station import (
    Calibration, PartialFailure, ProcessingStation, ReferenceReading,
)
from sample_storage import Sample, SampleStore


@pytest.fixture
def prepared():
    store = SampleStore()
    sample = Sample("K-1", 40)
    store.add(sample)
    return ProcessingStation(store), sample


@pytest.mark.parametrize(("operation", "expected"), [
    (Calibration(2), 42), (ReferenceReading(), 40),
])
def test_two_operations_use_the_same_coordinator(prepared, operation, expected):
    station, sample = prepared
    station.process(sample, operation)
    assert station.value == expected
    assert station.store.snapshot() == ()


def test_refusal_precedes_any_change(prepared):
    station, sample = prepared
    with pytest.raises(ValueError, match="poza zakresem"):
        station.process(sample, Calibration(70))
    assert station.value == 0
    assert station.store.snapshot()[0] is sample


def test_failure_after_local_effect_keeps_the_sample_but_not_old_state(prepared):
    station, sample = prepared
    with pytest.raises(OSError, match="zapis zewnętrzny"):
        station.process(sample, PartialFailure())
    assert station.value == 40
    assert station.store.snapshot()[0] is sample


def test_both_endpoints_are_valid(prepared):
    station, _ = prepared
    for value in (100, 0):
        station.set_value(value)
        assert station.value == value


def test_foreign_sample_cannot_change_the_reading(prepared):
    station, own = prepared
    foreign = Sample(own.name, own.value)
    with pytest.raises(ValueError, match="egzemplarza"):
        station.process(foreign, ReferenceReading())
    assert station.value == 0
    assert len(station.store.snapshot()) == 1
    assert station.store.snapshot()[0] is own
