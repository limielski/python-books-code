class Device:
    def __init__(self):
        self.base_power = 10
        self.extra_power = 3

    def __getattr__(self, name):
        if name == "power":
            return self.base_power + self.extra_power
        raise AttributeError(name)

device = Device()
print(device.power)  # 13
print(device.base_power)      # 10
