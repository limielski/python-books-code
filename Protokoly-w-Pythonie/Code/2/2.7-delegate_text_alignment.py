class Device:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge

    def __str__(self):
        return f"{self.name} ({self.charge} %)"

    def __format__(self, format_spec):
        if "|" in format_spec:
            view, text_spec = format_spec.split("|", 1)
        else:
            view, text_spec = format_spec, ""

        if view == "":
            text = str(self)
        elif view == "short":
            text = self.name
        elif view == "full":
            text = f"Urządzenie {self.name}, naładowanie: {self.charge} %"
        else:
            raise ValueError(f"Nieznany widok: {view!r}")

        return format(text, text_spec)


device = Device("Stanowisko A", 100)
print(f"|{device:short|>18}|")  # |      Stanowisko A|
print(f"|{device:short|<18}|")  # |Stanowisko A      |
print(f"{device:full}")        # Urządzenie Stanowisko A, naładowanie: 100 %
