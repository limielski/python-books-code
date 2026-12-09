class Reservoir:
    def __init__(self, label, stock, capacity):
        self.label = label
        self.stock = stock
        self.capacity = capacity


first = Reservoir("A1", 90, 120)
second = Reservoir("B1", 90, 120)
alias = first

first.stock -= 10
print(first is second)
print(first.stock, second.stock, alias.stock)
print(first.capacity, second.capacity)
