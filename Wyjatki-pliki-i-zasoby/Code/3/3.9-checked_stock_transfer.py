def transfer(stock, source, target, amount):
    if type(amount) is not int:
        raise TypeError("Wymagana liczba całkowita")
    if amount <= 0 or source == target:
        raise ValueError("Niedozwolony transfer")
    available = stock[source]
    previous = stock[target]
    if amount > available:
        raise ValueError("Za mały zapas")
    stock[source] = available - amount
    stock[target] = previous + amount


stock = {"A": 4, "B": 2}
for amount in (True, 0, -1, 5):
    try:
        transfer(stock, "A", "B", amount)
    except (TypeError, ValueError) as error:
        print(type(error).__name__, stock)

transfer(stock, "A", "B", 4)
print(stock, sum(stock.values()))
