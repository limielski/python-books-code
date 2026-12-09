class Reservoir:
    def __init__(self, stock):
        self.__stock = stock

    def get_stock(self):
        return self.__stock


reservoir = Reservoir(70)
reservoir.__stock = -1
print(reservoir.__stock, reservoir.get_stock())
print(sorted(vars(reservoir)))
reservoir._Reservoir__stock = -2
print(reservoir.get_stock())
