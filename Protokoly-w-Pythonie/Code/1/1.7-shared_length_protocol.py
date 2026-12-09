class Batch:
    def __init__(self, devices):
        self.devices = list(devices)

    def __len__(self):
        return len(self.devices)


class SampleTray:
    def __init__(self, items):
        self.items = list(items)

    def __len__(self):
        return len(self.items)


objects = [
    Batch(["Stanowisko A", "Stanowisko C"]),
    SampleTray(["Czujnik", "Próbka granitu", "Mapa"]),
]

for obj in objects:
    print(len(obj))
# 2
# 3
