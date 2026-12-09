class Reservoir:
    def __init__(self, label, stock, capacity=100):
        self.label = label
        self.stock = stock
        self.capacity = capacity
        self.history = []

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)
        self.history.append(self.stock)


first = Reservoir("A1", 80)
second = Reservoir("B1", 45)
live = first.history
snapshot = first.history.copy()
first.withdraw(15)
print(live, snapshot, second.history)
live.append(60)
print(first.stock, first.history)
