class Panel:
    def __init__(self, charge):
        self.charge = charge

    @property
    def charge(self):
        return self._charge

    @charge.setter
    def charge(self, new_charge):
        if new_charge < 0:
            raise ValueError("Charge cannot be negative!")
        self._charge = new_charge

# Użycie (identyczne jak w Kroku 5, ale czystsza definicja klasy):
panel = Panel(100)
panel.charge -= 20
print(panel.charge)     # 80
