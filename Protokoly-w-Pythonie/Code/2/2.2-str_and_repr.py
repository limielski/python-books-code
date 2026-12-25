class Device:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge

    def __str__(self):
        return f"Urządzenie {self.name} (Naładowanie: {self.charge} %)"

    def __repr__(self):
        return f"Device(name={self.name!r}, charge={self.charge!r})"


device = Device("Stanowisko A", 100)

# 1. Wywołanie dla użytkownika (uruchamia __str__):
print(device)         # Urządzenie Stanowisko A (Naładowanie: 100 %)
print(str(device))    # Urządzenie Stanowisko A (Naładowanie: 100 %)

# 2. Wywołanie dla programisty (uruchamia __repr__):
print(repr(device))   # Device(name='Stanowisko A', charge=100)
