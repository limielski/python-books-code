class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


first = Reservoir("A1", 60)
second = Reservoir("A1", 60)
print(first.label == second.label, first.stock == second.stock)
print(first is second)
second.withdraw(15)
print(first.stock, second.stock)
