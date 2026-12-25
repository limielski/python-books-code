class Device:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge

    def __repr__(self):
        cls_name = type(self).__name__
        name = getattr(self, "name", "<brak>")
        charge = getattr(self, "charge", "<brak>")
        return f"{cls_name}(name={name!r}, charge={charge!r})"

    def __str__(self):
        return f"{self.name} ({self.charge} %)"

    def __format__(self, format_spec):
        if format_spec == "short":
            return self.name
        if format_spec == "full":
            return f"Urządzenie {self.name} [{self.charge} %]"
        if format_spec == "":
            return str(self)
        raise ValueError(f"Nieznany widok: {format_spec!r}")


class RemoteDevice(Device):
    pass


w = RemoteDevice("Stanowisko B", 85)
print(repr(w))          # RemoteDevice(name='Stanowisko B', charge=85)
print(f"{w:short}")     # Stanowisko B
print(f"{w:full}")      # Urządzenie Stanowisko B [85 %]
