class Batch:
    def __init__(self, charge_units):
        self.charge_units = list(charge_units)

    def __len__(self):
        return len(self.charge_units)

    def __bool__(self):
        return any(charge > 0 for charge in self.charge_units)

registry = Batch([0, 0, 0])
print(len(registry))   # 3
print(bool(registry))  # False
registry.charge_units[1] = 25
print(bool(registry))  # True
