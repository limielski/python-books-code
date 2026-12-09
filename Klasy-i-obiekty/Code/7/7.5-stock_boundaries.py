class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)

    def refill(self, amount):
        self.stock = min(self.capacity, self.stock + amount)


reservoir = Reservoir("A1", 30)
for operation, amount in ((reservoir.withdraw, 30), (reservoir.withdraw, 30),
                          (reservoir.refill, 70), (reservoir.refill, 30),
                          (reservoir.refill, 30)):
    print(reservoir.stock, end=" -> ")
    operation(amount)
    print(reservoir.stock)
