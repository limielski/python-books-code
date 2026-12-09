class BrokenReservoir:
    def withdraw(amount):
        print("Wykonano ciało błędnej metody")


class Reservoir:
    def __init__(self, label, stock, capacity):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock -= amount


broken = BrokenReservoir()
try:
    broken.withdraw(20)
except TypeError as error:
    print("Zła definicja:", type(error).__name__)

a = Reservoir("A", 80, 120)
try:
    a.withdraw()
except TypeError as error:
    print("Brak ilości:", type(error).__name__)

print(a.stock)
