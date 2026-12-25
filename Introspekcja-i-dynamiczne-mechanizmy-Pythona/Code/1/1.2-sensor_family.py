from inspect import isclass


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 1.2")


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
    check(classification == expected)
    print(*classification)

relay = examples[2][0]
check(type(relay) is Relay and type(relay) is not Sensor)
check(issubclass(Relay, Sensor))
check(isclass(Relay) and not isclass(relay))
check(isinstance(True, int) and type(True) is bool)
