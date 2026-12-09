class Reservoir:
    def __init__(self, label, stock, capacity):
        self.label = label
        self.stock = stock
        self.capacity = capacity


def withdraw(reservoir, amount):
    reservoir.stock -= amount


a = Reservoir("A", 80, 120)
withdraw(a, 20)
print(a.label, a.stock)
