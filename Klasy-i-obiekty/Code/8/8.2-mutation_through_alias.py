class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


first = Reservoir("A1", 60)
registry = {"A1": first}
selected = registry["A1"]
print(selected is first)
selected.withdraw(15)
print(registry["A1"].stock, first.stock)
