class Reservoir:
    def __init__(self, label, stock, capacity=120):
        self.label = label
        self.stock = stock
        capacity = capacity


reservoir = Reservoir("A1", 90)
print(reservoir.label, reservoir.stock, reservoir.capacity)
