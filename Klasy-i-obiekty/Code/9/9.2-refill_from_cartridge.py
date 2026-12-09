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

    def refill_from(self, cartridge):
        self.stock = min(self.capacity, self.stock + cartridge.units)


reservoir = Reservoir("A1", 60)
cartridge = Cartridge("W-01", 20)
alias = cartridge
reservoir.refill_from(cartridge)
print(reservoir.stock, alias.units, alias is cartridge)
