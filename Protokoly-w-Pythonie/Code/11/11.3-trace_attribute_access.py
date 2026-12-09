class TracedDevice:
    def __init__(self, name):
        self.name = name

    def __getattribute__(self, name):
        if name != "name":
            print("Odczyt:", name)
        return object.__getattribute__(self, name)

device = TracedDevice("Stanowisko A")
print(device.name)  # Stanowisko A
