class Reservoir:
    def __init__(self, label, stock, capacity):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock -= amount


def perform(operation, amount):
    operation(amount)


a = Reservoir("A", 80, 120)
b = Reservoir("B", 100, 120)
selected = a
take_a = selected.withdraw
take_b = b.withdraw
selected = b

print(a.stock, b.stock)
print(take_a.__self__ is a, take_b.__self__ is b)
print(take_a.__func__ is take_b.__func__ is Reservoir.withdraw)
perform(take_a, 20)
print(a.stock, b.stock)
perform(take_b, 5)
print(a.stock, b.stock, selected is b)
