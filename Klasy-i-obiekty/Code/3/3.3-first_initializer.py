class Reservoir:
    def __init__(self):
        """Nadaj dane nowemu, pustemu zasobnikowi."""
        self.label = "roboczy"
        self.stock = 0
        self.capacity = 120


reservoir = Reservoir()
print(reservoir.label, reservoir.stock, reservoir.capacity)
