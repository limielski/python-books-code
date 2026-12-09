class Device:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge


device = Device("Stanowisko A", 100)
print(device)
# Wynik: <__main__.Device object at 0x000001F4A2B3C4D0>
