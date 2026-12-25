class Device:
    def __init__(self):
        self.base_power = 10
        self.extra_power = 3

device = Device()
try:
    print(device.power)
except AttributeError as exc:
    print(type(exc).__name__)  # AttributeError
