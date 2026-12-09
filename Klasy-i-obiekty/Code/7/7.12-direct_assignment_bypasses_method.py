def check_amount(amount):
    if type(amount) is not int:
        raise TypeError("Ilość musi być liczbą całkowitą")
    if amount < 0:
        raise ValueError("Ilość nie może być ujemna")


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

    def withdraw(self, amount):
        check_amount(amount)
        self.stock = max(0, self.stock - amount)

    def refill(self, amount):
        check_amount(amount)
        self.stock = min(self.capacity, self.stock + amount)



reservoir = Reservoir("A1", 40)
reservoir.withdraw(45)
print("Po wywołaniu metody:", reservoir.stock)
reservoir.stock = -100
print("Po przypisaniu:", reservoir.stock)
