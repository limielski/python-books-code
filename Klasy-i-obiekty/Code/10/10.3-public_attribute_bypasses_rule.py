class Reservoir:
    def __init__(self, stock, capacity=100):
        self.stock = stock
        self.capacity = capacity

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)


reservoir = Reservoir(100)
reservoir.withdraw(30)
print("Po metodzie:", reservoir.stock)
reservoir.stock = -100
print("Po przypisaniu:", reservoir.stock)
