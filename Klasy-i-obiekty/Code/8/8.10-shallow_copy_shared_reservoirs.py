class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


first = Reservoir("A1", 80)
catalog = [first, Reservoir("B1", 45)]
shortlist = catalog.copy()
print(shortlist is catalog, shortlist[0] is catalog[0])
shortlist[0].withdraw(15)
print(catalog[0].stock, shortlist[0].stock)
