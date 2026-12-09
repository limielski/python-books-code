class Cartridge:
    def __init__(self, label, units):
        if type(units) is not int:
            raise TypeError("Ilość musi być liczbą całkowitą")
        if units <= 0:
            raise ValueError("Wkład musi zawierać materiał")
        self.label = label
        self.units = units


class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity
        self.cartridges = []


first = Reservoir("A1", 60)
second = Reservoir("B1", 60)
cartridge = Cartridge("W-01", 20)
first.cartridges.append(cartridge)
print(len(first.cartridges), len(second.cartridges))
print(first.cartridges[0] is cartridge)
