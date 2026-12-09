class Device:
    def __init__(self, name, strength):
        self.name = name
        self.strength = strength

    def __lt__(self, other):
        if not isinstance(other, Device):
            return NotImplemented
        return (self.strength, self.name) < (other.strength, other.name)

devices = [Device("Stanowisko B", 80), Device("Stanowisko A", 90), Device("Stanowisko C", 80)]
print([h.name for h in sorted(devices)])  # ['Stanowisko B', 'Stanowisko C', 'Stanowisko A']
