class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)

    def refill(self, amount):
        self.stock = min(self.capacity, self.stock + amount)

    def has_stock(self):
        return self.stock > 0


reservoir = Reservoir("A1", 5)
for amount in (0, 5):
    reservoir.withdraw(amount)
    before = vars(reservoir).copy()
    print("Zapas dostępny" if reservoir.has_stock() else "Pusty zasobnik")
    print(vars(reservoir) == before)
