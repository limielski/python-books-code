class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


first = Reservoir("A1", 80)
alias = first
del first
print(alias.label, alias.stock)
