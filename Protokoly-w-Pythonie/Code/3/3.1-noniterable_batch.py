class Batch:
    def __init__(self, name):
        self.name = name
        self.devices = []

    def add(self, device_name):
        self.devices.append(device_name)


registry = Batch("Kalibracja 01")
registry.add("Stanowisko A")
registry.add("Stanowisko C")
registry.add("Stanowisko B")

# Próba uruchomienia pętli kończy się błędem:
# for device in registry:
#     print(device)
# TypeError: 'Batch' object is not iterable
