class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity


class Registry:
    def __init__(self):
        self.reservoirs = []

    def add(self, reservoir):
        if any(current is reservoir for current in self.reservoirs):
            return False
        self.reservoirs.append(reservoir)
        return True


registry = Registry()
print(len(registry.reservoirs))
registry.add(Reservoir("A1", 60))
registry.add(Reservoir("B1", 40))
print(len(registry.reservoirs))
