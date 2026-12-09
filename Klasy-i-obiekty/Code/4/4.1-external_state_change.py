class Reservoir:
    def __init__(self, label, stock, capacity):
        self.label = label
        self.stock = stock
        self.capacity = capacity


a = Reservoir("A", 80, 120)
a.stock -= 20
print(a.label, a.stock)
