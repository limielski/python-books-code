class MyProperty:
    def __init__(self, fget=None, fset=None):
        self.fget = fget  # Funkcja gettera
        self.fset = fset  # Funkcja settera

    def __get__(self, instance, owner):
        if instance is None:
            return self
        if self.fget is None:
            raise AttributeError("This attribute cannot be read!")
        return self.fget(instance)

    def __set__(self, instance, value):
        if self.fset is None:
            raise AttributeError("This attribute is read-only!")
        self.fset(instance, value)

    def setter(self, fset):
        # Zwraca nową instancję deskryptora uzupełnioną o funkcję settera
        return MyProperty(self.fget, fset)


class Panel:
    def __init__(self, charge):
        self.charge = charge

    @MyProperty
    def charge(self):
        return self._charge

    @charge.setter
    def charge(self, value):
        if value < 0:
            raise ValueError("Charge cannot be negative!")
        self._charge = value


# Użycie (odczyt i zapis jak we wbudowanym @property):
panel = Panel(100)
print(panel.charge)  # 100
panel.charge = 75
print(panel.charge)  # 75
# Panel(-1)        # ValueError także przy inicjalizacji
