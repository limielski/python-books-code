class Batch:
    def __init__(self, name):
        self.name = name
        self.devices = []

    def add(self, device):
        self.devices.append(device)


registry = Batch("Kalibracja 01")
registry.add("Stanowisko A")
registry.add("Stanowisko C")

print(len(registry))
# TypeError: object of type 'Batch' has no len()
