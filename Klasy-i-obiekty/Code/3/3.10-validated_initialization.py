class Reservoir:
    def __init__(self, label, stock, capacity=120):
        """Przyjmij niepuste oznaczenie i zapas w granicach pojemności."""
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


for label, stock, capacity in (
    ("A1", 0, 120),
    ("B1", 120, 120),
    ("C1", -1, 120),
    ("C2", 121, 120),
    ("C3", True, 120),
    ("C4", "90", 120),
    ("C5", 90.0, 120),
    ("C6", 0, 0),
    (" ", 0, 120),
):
    try:
        reservoir = Reservoir(label, stock, capacity)
    except (TypeError, ValueError) as error:
        print(type(error).__name__)
    else:
        print(reservoir.label, reservoir.stock, reservoir.capacity)
