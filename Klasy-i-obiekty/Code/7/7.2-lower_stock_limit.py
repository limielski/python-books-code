class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


reservoir = Reservoir("A1", 10)
result = reservoir.withdraw(40)
print(reservoir.stock, result)
