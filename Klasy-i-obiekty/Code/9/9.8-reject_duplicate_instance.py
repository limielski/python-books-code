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
first = Reservoir("A1", 60)
second = Reservoir("A1", 60)
added_first = registry.add(first)
added_duplicate = registry.add(first)
added_second = registry.add(second)
assert added_first and added_second
assert not added_duplicate
print([reservoir.label for reservoir in registry.reservoirs])
print(len(registry.reservoirs), registry.reservoirs[0] is registry.reservoirs[1])
