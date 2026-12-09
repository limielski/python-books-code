class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


reservoir = Reservoir("A1", 70)
reservoir.withdraw(20)
print(reservoir.stock)
reservoir.withdraw(50)
print(reservoir.stock)
reservoir.withdraw(0)
print(reservoir.stock)
