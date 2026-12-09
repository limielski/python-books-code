class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


first = Reservoir("A1", 60)
second = Reservoir("A1", 60)
alias = first
print(first == second, first is second)
print(first == alias, first is alias)
print(vars(first) == vars(second))
