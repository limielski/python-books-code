class Reservoir:
    def __init__(self, label, stock, capacity=120, history=None):
        self.label = label
        self.stock = stock
        self.capacity = capacity
        self.history = [] if history is None else list(history)


first = Reservoir("A1", 90)
second = Reservoir("B1", 90)
first.history.append(85)
print(first.history, second.history, first.history is second.history)

readings = [70]
third = Reservoir("C1", 70, history=readings)
readings.append(65)
third.history.append(60)
print(readings, third.history, readings is third.history)
