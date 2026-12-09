class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)

    def refill(self, amount):
        self.stock = min(self.capacity, self.stock + amount)


reservoir = Reservoir("A1", 90)
reservoir.refill(5)
print(reservoir.stock)
reservoir.refill(30)
print(reservoir.stock)
print(reservoir.capacity)
