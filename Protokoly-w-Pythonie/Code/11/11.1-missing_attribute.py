class Device:
    def __init__(self):
        self.strength = 10
        self.equipment_bonus = 3

device = Device()
try:
    print(device.power)
except AttributeError as exc:
    print(type(exc).__name__)  # AttributeError
