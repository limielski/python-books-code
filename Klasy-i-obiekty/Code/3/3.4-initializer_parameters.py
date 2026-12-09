class Reservoir:
    def __init__(self, label, stock, capacity):
        self.label = label
        self.stock = stock
        self.capacity = capacity


first = Reservoir("A1", 90, 120)
second = Reservoir(capacity=120, label="B1", stock=70)
print(first.label, first.stock, first.capacity)
print(second.label, second.stock, second.capacity)
