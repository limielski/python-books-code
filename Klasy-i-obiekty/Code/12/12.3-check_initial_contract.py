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


def rejects(error_type, operation, *arguments):
    try:
        operation(*arguments)
    except error_type:
        return
    raise AssertionError(f"Oczekiwano {error_type.__name__}")


if not __debug__:
    raise SystemExit("Włącz asercje. Uruchom testy bez -O i -OO.")

assert Reservoir("A1", 0).get_stock() == 0
assert Reservoir("A1", 100).get_stock() == 100
rejects(ValueError, Reservoir, " ", 50)
rejects(ValueError, Reservoir, "A1", 101)
rejects(ValueError, Reservoir, "A1", 0, 0)
rejects(TypeError, Reservoir, "A1", True)
reservoir = Reservoir("A1", 40)
rejects(ValueError, reservoir.withdraw, -10)
assert reservoir.get_stock() == 40
print("Sprawdzono stan początkowy i odmowę pobrania")
