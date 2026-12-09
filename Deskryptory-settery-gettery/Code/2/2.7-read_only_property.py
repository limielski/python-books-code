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

    # Właściwość tylko do odczytu (brak @is_powered.setter!)
    @property
    def is_powered(self):
        return self._charge > 0

# Użycie:
panel = Panel(100)
print(panel.is_powered)     # True (wyliczone na bieżąco)

panel.charge = 0
print(panel.is_powered)     # False (zaktualizowało się automatycznie!)

# Próba ręcznej zmiany zablokowana przez Pythona:
# panel.is_powered = True   # Rzuci AttributeError: property 'is_powered' of 'Panel' object has no setter
