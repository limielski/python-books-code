class Reservoir:
    def __init__(self, label, stock, capacity):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock -= amount


a = Reservoir("A", 80, 120)
b = Reservoir("B", 80, 120)

a.withdraw(20)
Reservoir.withdraw(b, 20)
print(a.label, a.stock)
print(b.label, b.stock)
print(a.stock == b.stock, a is b)
