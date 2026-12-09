class Device:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge

    def __eq__(self, other):
        if not isinstance(other, Device):
            return NotImplemented
        return (self.name, self.charge) == (other.name, other.charge)

first = Device("Stanowisko A", 100)
second = Device("Stanowisko A", 100)
print(first == second)  # True
print(first is second)  # False
