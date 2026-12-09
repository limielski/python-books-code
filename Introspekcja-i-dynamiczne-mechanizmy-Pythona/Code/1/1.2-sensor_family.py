from inspect import isclass


class Sensor:
    def __init__(self, value):
        self.value = value


class Relay(Sensor):
    pass


class CalibratedRelay(Relay):
    pass


def identify(device):
    return type(device).__name__, isinstance(device, Sensor)


examples = (
    (Sensor(12), ("Sensor", True)),
    (Sensor(0), ("Sensor", True)),
    (Relay(8), ("Relay", True)),
    (CalibratedRelay(-1), ("CalibratedRelay", True)),
    ("A-01", ("str", False)),
)
for device, expected in examples:
    classification = identify(device)
    assert classification == expected
    print(*classification)

relay = examples[2][0]
assert type(relay) is Relay and type(relay) is not Sensor
assert issubclass(Relay, Sensor)
assert isclass(Relay) and not isclass(relay)
assert isinstance(True, int) and type(True) is bool
