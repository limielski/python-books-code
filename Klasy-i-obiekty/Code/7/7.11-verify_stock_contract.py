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

    def withdraw(self, amount):
        check_amount(amount)
        self.stock = max(0, self.stock - amount)

    def refill(self, amount):
        check_amount(amount)
        self.stock = min(self.capacity, self.stock + amount)


if not __debug__:
    raise SystemExit("Włącz asercje. Uruchom testy bez -O i -OO.")

reservoir = Reservoir("A1", 30)
for operation, amount, expected in (
    (reservoir.withdraw, 30, 0),
    (reservoir.refill, 0, 0),
    (reservoir.refill, 100, 100),
    (reservoir.refill, 40, 100),
    (reservoir.withdraw, 150, 0),
    (reservoir.refill, 1, 1),
):
    operation(amount)
    details = (operation.__name__, amount, reservoir.stock)
    assert reservoir.stock == expected, details
    assert 0 <= reservoir.stock <= reservoir.capacity

for operation in (reservoir.withdraw, reservoir.refill):
    for argument, expected_error in (
        (-1, ValueError), (False, TypeError), ("2", TypeError), (2.5, TypeError)
    ):
        before = vars(reservoir).copy()
        try:
            operation(argument)
        except expected_error:
            assert vars(reservoir) == before
        else:
            raise AssertionError(f"Nie odrzucono {argument!r}")

print("Sprawdzono granice, niepoprawne argumenty i stan po odmowie")
