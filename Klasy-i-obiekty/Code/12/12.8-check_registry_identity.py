def checked_integer(value, label):
    if type(value) is not int:
        raise TypeError(f"{label} musi być liczbą całkowitą")


class Reservoir:
    def __init__(self, label, stock, capacity=100):
        if not isinstance(label, str):
            raise TypeError("Oznaczenie musi być napisem")
        if not label.strip():
            raise ValueError("Oznaczenie nie może być puste")
        checked_integer(capacity, "Pojemność")
        checked_integer(stock, "Zapas")
        if capacity <= 0 or not 0 <= stock <= capacity:
            raise ValueError("Zapas poza zakresem dodatniej pojemności")

        self.label = label
        self.capacity = capacity
        self._stock = stock
        self._cartridges = []

    def get_stock(self):
        return self._stock

    def withdraw(self, requested):
        checked_integer(requested, "Żądanie")
        if requested < 0:
            raise ValueError("Żądanie nie może być ujemne")
        taken = min(self._stock, requested)
        self._stock -= taken
        return taken


class Registry:
    def __init__(self):
        self.reservoirs = []

    def add(self, reservoir):
        if any(current is reservoir for current in self.reservoirs):
            return False
        self.reservoirs.append(reservoir)
        return True

    def lowest(self):
        result = None
        for reservoir in self.reservoirs:
            if result is None or reservoir.get_stock() < result.get_stock():
                result = reservoir
        return result


registry = Registry()
first = Reservoir("A1", 50)
second = Reservoir("B1", 40)
added_first = registry.add(first)
added_second = registry.add(second)
assert added_first and added_second
selected = registry.lowest()
assert selected is second
selected.withdraw(10)
assert registry.reservoirs[1].get_stock() == 30
assert first.get_stock() == 50
print("Rejestr wskazuje ten sam obiekt")
