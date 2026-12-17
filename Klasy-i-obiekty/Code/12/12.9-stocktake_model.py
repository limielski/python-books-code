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

    def pending_cartridges(self):
        return tuple(self._cartridges)

    def add_cartridge(self, cartridge):
        if cartridge._used or cartridge._owner is not None:
            return False
        self._cartridges.append(cartridge)
        cartridge._owner = self
        return True

    def use(self, cartridge):
        if cartridge._owner is not self or cartridge._used:
            return False
        for index, current in enumerate(self._cartridges):
            if current is cartridge:
                units = cartridge.units
                if type(units) is not int or units <= 0:
                    return False
                new_stock = self._stock + units
                if new_stock > self.capacity:
                    return False
                self._stock = new_stock
                self._cartridges.pop(index)
                cartridge._owner = None
                cartridge._used = True
                return True
        return False


class Cartridge:
    def __init__(self, label, units):
        if not isinstance(label, str):
            raise TypeError("Oznaczenie musi być napisem")
        if not label.strip():
            raise ValueError("Oznaczenie nie może być puste")
        checked_integer(units, "Ilość")
        if units <= 0:
            raise ValueError("Ilość musi być dodatnia")

        self.label = label
        self.units = units
        self._owner = None
        self._used = False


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


if __name__ == "__main__":
    registry = Registry()
    first = Reservoir("A1", 80)
    second = Reservoir("B1", 40)
    cartridge = Cartridge("W-01", 20)
    registry.add(first)
    registry.add(second)
    second.add_cartridge(cartridge)

    chosen = registry.lowest()
    print("Wybrano:", chosen.label, chosen.get_stock())
    print("Uzupełnienie:", chosen.use(cartridge), chosen.get_stock())
    print("Ponowna próba:", chosen.use(cartridge))
    print("Pierwszy zasobnik:", first.get_stock())
