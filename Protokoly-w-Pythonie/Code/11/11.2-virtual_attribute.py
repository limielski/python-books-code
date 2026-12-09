class Device:
    def __init__(self):
        self.strength = 10
        self.equipment_bonus = 3

    def __getattr__(self, name):
        if name == "power":
            return self.strength + self.equipment_bonus
        raise AttributeError(name)

device = Device()
print(device.power)  # 13
print(device.strength)      # 10
