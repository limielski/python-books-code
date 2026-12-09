class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


catalog = [Reservoir("A1", 80), Reservoir("B1", 45)]
shortlist = catalog.copy()
shortlist.pop()
shortlist.append(Reservoir("C1", 30))
shortlist.append(Reservoir("D1", 25))
print([pool.label for pool in catalog])
print([pool.label for pool in shortlist])
print(len(catalog), len(shortlist), catalog[0] is shortlist[0])
