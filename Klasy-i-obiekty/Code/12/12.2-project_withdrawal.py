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


reservoir = Reservoir("A1", 20)
for amount in (5, 25, 0):
    print(reservoir.withdraw(amount), reservoir.get_stock())
