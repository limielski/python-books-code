class Reservoir:
    def __init__(self, stock):
        if type(stock) is not int:
            raise TypeError("Zapas musi być liczbą całkowitą")
        if not 0 <= stock <= 100:
            raise ValueError("Zapas poza zakresem")
        self.stock = stock


try:
    Reservoir(-1)
except ValueError as error:
    print(type(error).__name__)
reservoir = Reservoir(70)
reservoir.stock = -1
print(reservoir.stock)
