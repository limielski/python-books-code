def check_amount(amount):
    if type(amount) is not int:
        raise TypeError("Ilość musi być liczbą całkowitą")
    if amount < 0:
        raise ValueError("Ilość nie może być ujemna")


class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        check_amount(amount)
        self.stock = max(0, self.stock - amount)

    def refill(self, amount):
        check_amount(amount)
        self.stock = min(self.capacity, self.stock + amount)


reservoir = Reservoir("A1", 50)
for operation in (reservoir.withdraw, reservoir.refill):
    for amount in (True, "5", 5.0, -5, 0):
        before = vars(reservoir).copy()
        try:
            result = operation(amount)
        except (TypeError, ValueError) as error:
            print(repr(amount), type(error).__name__, vars(reservoir) == before)
        else:
            print(repr(amount), result, vars(reservoir) == before)
