import pytest

from measurement_contract import Meter, project


def test_meter_requires_exact_integers() -> None:
    with pytest.raises(TypeError):
        Meter(True)
    meter = Meter(0)
    with pytest.raises(TypeError):
        meter.apply(True)
    assert meter.value == 0
    meter.apply(100)
    assert meter.value == 100
    meter.apply(-100)
    assert meter.value == 0
    with pytest.raises(ValueError):
        meter.apply(-1)
    assert meter.value == 0


def test_prediction_and_change_agree_with_hand_calculation() -> None:
    assert project(40, 2) == 42
    meter = Meter(40)
    meter.apply(2)
    assert meter.value == 42
