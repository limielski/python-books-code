class Cartridge:
    def __init__(self, label, units):
        if type(units) is not int:
            raise TypeError("Ilość musi być liczbą całkowitą")
        if units <= 0:
            raise ValueError("Wkład musi zawierać materiał")
        self.label = label
        self.units = units
        self._owner = None
        self._used = False


class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity
        self.cartridges = []

    def withdraw(self, amount):
        if type(amount) is not int:
            raise TypeError("Ilość musi być liczbą całkowitą")
        if amount < 0:
            raise ValueError("Ilość nie może być ujemna")
        self.stock = max(0, self.stock - amount)

    def add_cartridge(self, cartridge):
        if cartridge._used or cartridge._owner is not None:
            return False
        self.cartridges.append(cartridge)
        cartridge._owner = self
        return True

    def use(self, cartridge):
        if cartridge._owner is not self or cartridge._used:
            return False
        for index, current in enumerate(self.cartridges):
            if current is cartridge:
                new_stock = self.stock + cartridge.units
                if new_stock > self.capacity:
                    return False
                self.stock = new_stock
                self.cartridges.pop(index)
                cartridge._owner = None
                cartridge._used = True
                return True
        return False


first = Reservoir("A1", 60)
second = Reservoir("B1", 60)
loaded = Cartridge("W-01", 20)
lookalike = Cartridge("W-01", 20)
print(first.add_cartridge(loaded), first.add_cartridge(loaded))
print(second.add_cartridge(loaded), first.use(lookalike))
print(first.stock, len(first.cartridges))
print(first.use(loaded), first.stock, len(first.cartridges))
print(first.use(loaded), second.add_cartridge(loaded))
print(first.stock, second.stock, len(second.cartridges))
