class Batch:
    def __init__(self, name):
        self.name = name
        self.devices = []

    def add(self, device):
        self.devices.append(device)


registry = Batch("Wilki")
registry.add("Stanowisko A")
registry.add("Stanowisko C")

print(len(registry))
# TypeError: object of type 'Batch' has no len()
