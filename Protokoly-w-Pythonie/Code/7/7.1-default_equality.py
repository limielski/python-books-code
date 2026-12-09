class Device:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge

saved = Device("Stanowisko A", 100)
restored = Device("Stanowisko A", 100)
print(saved == restored)  # False
print(saved is restored)  # False
