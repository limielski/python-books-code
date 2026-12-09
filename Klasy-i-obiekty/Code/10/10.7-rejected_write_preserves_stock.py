class Reservoir:
    def __init__(self, stock, capacity=100):
        if type(capacity) is not int:
            raise TypeError("Pojemność musi być liczbą całkowitą")
        if capacity <= 0:
            raise ValueError("Pojemność musi być dodatnia")
        self.capacity = capacity
        self.set_stock(stock)

    def set_stock(self, stock):
        if type(stock) is not int:
            raise TypeError("Zapas musi być liczbą całkowitą")
        if not 0 <= stock <= self.capacity:
            raise ValueError("Zapas poza zakresem")
        self._stock = stock

    def get_stock(self):
        return self._stock


reservoir = Reservoir(70)
for stock in (-100, 101, False, "80"):
    before = vars(reservoir).copy()
    try:
        reservoir.set_stock(stock)
    except (TypeError, ValueError) as error:
        print(type(error).__name__, vars(reservoir) == before)
