class Reservoir:
    def __init__(self, stock):
        self._stock = stock

    def get_stock(self):
        return self._stock


reservoir = Reservoir(70)
print(reservoir.get_stock())
reservoir._stock = -100
print(reservoir.get_stock())
