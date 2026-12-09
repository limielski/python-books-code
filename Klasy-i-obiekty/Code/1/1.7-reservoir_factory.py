def make_reservoir(label, stock, capacity):
    if type(stock) is not int or type(capacity) is not int:
        raise TypeError("Zapas i pojemność muszą być liczbami całkowitymi")
    if capacity <= 0 or not 0 <= stock <= capacity:
        raise ValueError("Zapas musi mieścić się w dodatniej pojemności")
    return {"label": label, "stock": stock, "capacity": capacity}


first = make_reservoir("A1", 0, 120)
second = make_reservoir("B1", 120, 120)
print(first)
print(second)
for invalid_stock in (True, 121):
    try:
        make_reservoir("C1", invalid_stock, 120)
    except (TypeError, ValueError) as error:
        print(type(error).__name__)
