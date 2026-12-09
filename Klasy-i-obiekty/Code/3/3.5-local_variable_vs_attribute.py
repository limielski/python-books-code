class Reservoir:
    def __init__(self, label, stock, capacity, journal=False):
        self.label = label
        self.stock = stock
        self.capacity = capacity
        free = capacity - stock
        print("Wolne jednostki:", free)
        if journal:
            self.history = []


reservoir = Reservoir("A1", 90, 120)
print("Atrybuty wskazane przez składnię:", sorted(Reservoir.__static_attributes__))
print("Atrybuty tej instancji:", sorted(vars(reservoir)))
