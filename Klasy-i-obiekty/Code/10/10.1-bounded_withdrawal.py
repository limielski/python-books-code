class Reservoir:
    def __init__(self, stock, capacity=100):
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


reservoir = Reservoir(100)
reservoir.withdraw(30)
print(reservoir.stock)
reservoir.withdraw(100)
print(reservoir.stock)
