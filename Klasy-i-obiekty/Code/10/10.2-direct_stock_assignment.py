class Reservoir:
    def __init__(self, stock, capacity=100):
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


reservoir = Reservoir(70)
reservoir.stock = -100
print(reservoir.stock)
