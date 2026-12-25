class Device:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge

    def __repr__(self):
        return f"Device(name={self.name!r}, charge={self.charge!r})"

    def __str__(self):
        return f"{self.name} ({self.charge} %)"

    def __format__(self, format_spec):
        if format_spec == "":
            return str(self)
        if format_spec == "short":
            return self.name
        if format_spec == "full":
            return f"Urządzenie {self.name}, naładowanie: {self.charge} %"
        raise ValueError(f"Nieznany format statusu: {format_spec!r}")


device = Device("Stanowisko A", 100)
print(f"{device}")                # Stanowisko A (100 %)
print(f"{device:short}")          # Stanowisko A
print(f"{device:full}")           # Urządzenie Stanowisko A, naładowanie: 100 %
print(format(device, "short"))    # Stanowisko A
print(f"{device!r}")              # Device(name='Stanowisko A', charge=100)
