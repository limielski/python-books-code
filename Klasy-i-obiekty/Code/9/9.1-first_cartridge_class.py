class Cartridge:
    def __init__(self, label, units):
        if type(units) is not int:
            raise TypeError("Ilość musi być liczbą całkowitą")
        if units <= 0:
            raise ValueError("Wkład musi zawierać materiał")
        self.label = label
        self.units = units


first = Cartridge("W-01", 20)
second = Cartridge("W-01", 20)
print(first.label, first.units)
print(first.units == second.units, first is second)
