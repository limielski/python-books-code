class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


first = Reservoir("A1", 80)
alias = first
new = Reservoir(first.label, first.stock, first.capacity)
first.withdraw(10)
print(alias.stock, new.stock)
alias = new
alias.withdraw(20)
print(first.stock, new.stock, alias is new)
