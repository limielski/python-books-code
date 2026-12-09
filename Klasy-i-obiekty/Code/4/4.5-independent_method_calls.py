class Reservoir:
    def __init__(self, label, stock, capacity):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock -= amount

    def refill(self, amount):
        self.stock += amount


a = Reservoir("A", 80, 120)
b = Reservoir("B", 100, 120)
alias = a

print(a.stock, b.stock)
a.withdraw(20)
print(a.stock, b.stock)
b.withdraw(5)
print(a.stock, b.stock)
alias.refill(10)
print(a.stock, b.stock)
print(alias is a)
assert (a.stock, b.stock) == (70, 95)
