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


class Registry:
    def __init__(self):
        self.reservoirs = []

    def add(self, reservoir):
        if any(current is reservoir for current in self.reservoirs):
            return False
        self.reservoirs.append(reservoir)
        return True


if not __debug__:
    raise SystemExit("Włącz asercje. Uruchom testy bez -O i -OO.")

registry = Registry()
first = Reservoir("A1", 90)
second = Reservoir("B1", 40)
added_first = registry.add(first)
added_second = registry.add(second)
added_again = registry.add(second)
assert added_first and added_second and not added_again

cartridge = Cartridge("W-01", 20)
twin = Cartridge("W-01", 20)
added_original = first.add_cartridge(cartridge)
added_twin = first.add_cartridge(twin)
assert added_original and added_twin
before = (first.stock, tuple(first.cartridges),
          cartridge._owner, cartridge._used)
used_over_limit = first.use(cartridge)
assert not used_over_limit
after = (first.stock, tuple(first.cartridges),
         cartridge._owner, cartridge._used)
assert after == before

used_by_other = second.use(cartridge)
added_to_other = second.add_cartridge(cartridge)
assert not used_by_other and not added_to_other
first.withdraw(10)
used_twin = first.use(twin)
assert used_twin and first.stock == 100
assert len(first.cartridges) == 1 and first.cartridges[0] is cartridge
used_again = first.use(twin)
added_after_use = second.add_cartridge(twin)
assert not used_again and not added_after_use
assert second.stock == 40
print("Sprawdzono: własność, tożsamość wkładu, granicę i stan po odmowie")
