from copy import replace
from dataclasses import dataclass

import pytest


class BasicStation:
    capabilities = (False, False)


class BatteryStation(BasicStation):
    capabilities = (True, False)


class RecordingStation(BasicStation):
    capabilities = (False, True)


class BatteryRecordingStation(BasicStation):
    capabilities = (True, True)


@dataclass(frozen=True)
class Equipment:
    battery: bool = False
    recorder: bool = False

    def __post_init__(self):
        if type(self.battery) is not bool or type(self.recorder) is not bool:
            raise TypeError("Wyposażenie wymaga wartości logicznych")


class Station:
    def __init__(self, equipment):
        self.battery = [100] if equipment.battery else None
        self.records = [] if equipment.recorder else None

    @property
    def capabilities(self):
        return self.battery is not None, self.records is not None

    def record(self, value):
        if self.records is None:
            return False
        self.records.append(value)
        return True


@pytest.mark.parametrize(
    ("legacy", "options", "expected"),
    [
        (BasicStation, Equipment(False, False), (False, False)),
        (BatteryStation, Equipment(True, False), (True, False)),
        (RecordingStation, Equipment(False, True), (False, True)),
        (BatteryRecordingStation, Equipment(True, True), (True, True)),
    ],
)
def test_four_configurations(legacy, options, expected):
    assert legacy().capabilities == Station(options).capabilities == expected


def test_new_configuration_does_not_share_mutable_components():
    original = Equipment(battery=True)
    updated = replace(original, recorder=True)
    first, second = Station(updated), Station(updated)

    first.battery[0] = 90
    assert first.record(42) is True
    assert first.records == [42]

    assert original.recorder is False and updated.recorder is True
    assert second.battery == [100] and second.records == []
    assert first.battery is not second.battery
    assert first.records is not second.records
    assert Station(original).record(42) is False


@pytest.mark.parametrize("invalid", [1, "tak", None])
def test_config_requires_bool(invalid):
    with pytest.raises(TypeError, match="wartości logicznych"):
        Equipment(recorder=invalid)


def test_battery_flag_rejects_an_integer():
    with pytest.raises(TypeError):
        Equipment(battery=1)
