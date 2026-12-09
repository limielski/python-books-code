class Reservoir:
    def __init__(self, label, stock, capacity=120):
        self.label = label
        self.stock = stock
        self.capacity = capacity


first = Reservoir("A1", 90)
second = Reservoir("B1", 80, capacity=100)
first.capacity = 95
third = Reservoir("C1", 50)

print(first.capacity, second.capacity, third.capacity)
