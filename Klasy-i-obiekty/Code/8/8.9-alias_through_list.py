class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


first = Reservoir("A1", 80)
registry = [first, Reservoir("B1", 45)]
registry[0].withdraw(15)
print(first.stock, registry[0].stock)
print(first is registry[0])
