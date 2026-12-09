class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        if amount < 0:
            raise ValueError("Pobranie nie może być ujemne")
        self.stock = max(0, self.stock - amount)


reservoir = Reservoir("A1", 50)
before = vars(reservoir).copy()
try:
    reservoir.withdraw(-5)
except ValueError as error:
    print(type(error).__name__, vars(reservoir) == before)
