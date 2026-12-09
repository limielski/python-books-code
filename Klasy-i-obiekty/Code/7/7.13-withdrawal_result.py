def check_amount(amount):
    if type(amount) is not int:
        raise TypeError("Ilość musi być liczbą całkowitą")
    if amount < 0:
        raise ValueError("Ilość nie może być ujemna")


class Reservoir:
    def __init__(self, label, stock, capacity=100):
        if not isinstance(label, str):
            raise TypeError("Oznaczenie musi być napisem")
        if type(stock) is not int or type(capacity) is not int:
            raise TypeError("Zapas i pojemność muszą być liczbami całkowitymi")
        if not label.strip():
            raise ValueError("Oznaczenie nie może być puste")
        if capacity <= 0 or not 0 <= stock <= capacity:
            raise ValueError("Zapas musi mieścić się w dodatniej pojemności")

        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw_up_to(self, amount):
        check_amount(amount)
        taken = min(self.stock, amount)
        self.stock -= taken
        return taken


reservoir = Reservoir("A1", 10)
for requested in (4, 8, 2, 0):
    before = reservoir.stock
    taken = reservoir.withdraw_up_to(requested)
    print("żądano, pobrano, pozostało:", requested, taken, reservoir.stock)
    assert 0 <= taken <= requested
    assert before == taken + reservoir.stock
try:
    reservoir.withdraw_up_to(-1)
except ValueError as error:
    print(type(error).__name__, reservoir.stock)
