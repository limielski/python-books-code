class Reservoir:
    def __init__(self, label, stock, capacity=100):
        if not isinstance(label, str):
            raise TypeError("Oznaczenie musi być napisem")
        if type(stock) is not int or type(capacity) is not int:
            raise TypeError("Zapas i pojemność muszą być liczbami całkowitymi")
        if not label.strip():
            raise ValueError("Oznaczenie nie może być puste")
        if capacity <= 0 or not 0 <= stock <= capacity:
            raise ValueError("Zapas musi mieścić się w dodatniej pojemności")

        self.label = label
        self.stock = stock
        self.capacity = capacity


for stock, capacity in ((0, 100), (100, 100), (-1, 100), (101, 100),
                        (True, 100), (0, 0)):
    try:
        reservoir = Reservoir("A1", stock, capacity)
    except (TypeError, ValueError) as error:
        print(type(error).__name__)
    else:
        print(reservoir.stock, reservoir.capacity)
