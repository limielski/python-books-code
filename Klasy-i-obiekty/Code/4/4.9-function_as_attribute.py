class Reservoir:
    def __init__(self, label, stock, capacity):
        self.label = label
        self.stock = stock
        self.capacity = capacity


def withdraw(reservoir, amount):
    reservoir.stock -= amount


Reservoir.withdraw = withdraw
a = Reservoir("A", 80, 120)
b = Reservoir("B", 80, 120)
b.withdraw = withdraw

take_a = a.withdraw
take_b = b.withdraw
print(type(take_a).__name__, type(take_b).__name__)
print(take_a.__self__ is a, take_a.__func__ is withdraw)
print(Reservoir.withdraw is withdraw, take_b is withdraw)

take_a(20)
take_b(b, 20)
print(a.stock, b.stock)
