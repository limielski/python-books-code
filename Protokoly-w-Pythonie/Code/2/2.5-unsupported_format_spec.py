class Device:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge

    def __str__(self):
        return f"{self.name} ({self.charge} %)"


device = Device("Stanowisko A", 100)
print(f"{device}")          # Stanowisko A (100 %)
# print(f"{device:short}")  # TypeError: unsupported format string passed to Device.__format__
