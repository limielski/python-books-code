def stock_after_withdrawal(stock, requested):
    if type(requested) is not int:
        raise TypeError("Żądanie musi być liczbą całkowitą")
    if requested < 0:
        raise ValueError("Żądanie nie może być ujemne")
    return max(0, stock - requested)


def updated_record(record, requested):
    stock = stock_after_withdrawal(record["stock"], requested)
    return {**record, "stock": stock}


class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, requested):
        self.stock = stock_after_withdrawal(self.stock, requested)

    def refill(self, amount):
        if type(amount) is not int:
            raise TypeError("Uzupełnienie musi być liczbą całkowitą")
        if amount < 0:
            raise ValueError("Uzupełnienie nie może być ujemne")
        self.stock = min(self.capacity, self.stock + amount)


stock = 100
print("Funkcja:", stock, stock_after_withdrawal(stock, 30))
record = {"label": "A1", "stock": 100, "history": [100]}
updated = updated_record(record, 30)
print("Rekordy:", record["stock"], updated["stock"], record is updated)
print("Wspólna historia:", record["history"] is updated["history"])

first = Reservoir("A1", 100)
second = Reservoir("B1", 100)
first.withdraw(30)
print("Po pobraniu:", first.stock, second.stock)
first.refill(10)
print("Po uzupełnieniu:", first.stock, second.stock)
