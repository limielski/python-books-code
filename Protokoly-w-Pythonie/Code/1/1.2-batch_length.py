class Batch:
    def __init__(self, name):
        self.name = name
        self.devices = []

    def add(self, device):
        self.devices.append(device)

    def __len__(self):
        return len(self.devices)


registry = Batch("Kalibracja 01")
registry.add("Stanowisko A")
registry.add("Stanowisko C")

print(len(registry))  # 2
