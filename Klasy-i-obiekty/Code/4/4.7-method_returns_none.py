class Reservoir:
    def __init__(self, label, stock, capacity):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock -= amount


a = Reservoir("A", 100, 120)
result = a.withdraw(20)
print(a.stock)
print(result)
print(result is None)
