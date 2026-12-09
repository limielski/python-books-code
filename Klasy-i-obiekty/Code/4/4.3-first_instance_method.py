class Reservoir:
    def __init__(self, label, stock, capacity):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock -= amount


a = Reservoir("A", 80, 120)
a.withdraw(20)
print(a.label, a.stock)
