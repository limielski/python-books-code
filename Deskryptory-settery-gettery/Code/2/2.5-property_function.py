class Panel:
    def __init__(self, charge):
        self.charge = charge

    def get_charge(self):
        return self._charge

    def set_charge(self, new_charge):
        if new_charge < 0:
            raise ValueError("Charge cannot be negative!")
        self._charge = new_charge

    # Pomost: podpinamy nasze metody pod wspólną nazwę 'charge'
    charge = property(get_charge, set_charge)

# Użycie (wraca czysta składnia, a walidacja nadal działa!):
panel = Panel(100)
panel.charge -= 20      # Wywoła get_charge(), a następnie set_charge(80)
print(panel.charge)     # 80
# panel.charge = -500   # Rzuci ValueError!
