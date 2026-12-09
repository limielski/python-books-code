from unittest.mock import Mock

import pytest

from lab_session import CalibrateSample, OperationRegistry, Session, record_reading
from numbered_storage import BoxAdapter, NumberedBox
from processing_station import ProcessingStation
from sample_storage import Sample, SampleStore


def test_registration_does_not_run_the_operation():
    registry = OperationRegistry()
    function = Mock(return_value=42)
    registry.register("odczyt", function)
    session = Session(registry)
    function.assert_not_called()
    assert session.run("odczyt", object(), object()) is None
    function.assert_called_once()


def test_registry_rejects_bad_names_duplicates_and_non_callables():
    registry = OperationRegistry()
    with pytest.raises(ValueError, match="Nazwa"):
        registry.register("  ", record_reading)
    with pytest.raises(TypeError, match="wywoływalna"):
        registry.register("odczyt", 42)
    registry.register("odczyt", record_reading)
    with pytest.raises(ValueError, match="istnieje"):
        registry.register("odczyt", record_reading)
    assert registry.freeze()["odczyt"] is record_reading


@pytest.mark.parametrize("store", [SampleStore, lambda: BoxAdapter(NumberedBox())])
def test_sessions_hold_their_configuration_but_not_a_deep_copy(store):
    target = ProcessingStation(store())
    sample = Sample("K-1", 40)
    target.store.add(sample)
    registry = OperationRegistry()
    calibration = CalibrateSample(2)
    registry.register("kalibracja", calibration)
    old = Session(registry)
    registry.register("odczyt", record_reading)
    current = Session(registry)

    with pytest.raises(ValueError, match="Nieznana"):
        old.run("odczyt", target, sample)
    with pytest.raises(TypeError, match="stanowiska"):
        current.run("kalibracja", object(), sample)
    assert target.value == 0 and target.store.snapshot()[0] is sample

    assert current.run("odczyt", target, sample) is None
    assert current.run("odczyt", target, sample) is None
    assert target.value == 40 and target.store.snapshot()[0] is sample
    calibration.offset = 3
    assert old.run("kalibracja", target, sample) is None
    assert target.value == 43 and target.store.snapshot() == ()

    with pytest.raises(ValueError, match="egzemplarza"):
        old.run("kalibracja", target, sample)
    assert target.value == 43


def test_callable_does_not_establish_a_compatible_signature():
    registry = OperationRegistry()
    registry.register("odczyt", lambda: None)
    with pytest.raises(TypeError):
        Session(registry).run("odczyt", object(), object())
