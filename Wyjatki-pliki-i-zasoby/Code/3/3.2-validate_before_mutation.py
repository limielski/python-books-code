def reserve(stock, name, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    available = stock[name]
    if amount > available:
        raise ValueError("insufficient stock")
    stock[name] = available - amount


stock = {"U": 5}
for amount in (7, -1, 2):
    try:
        reserve(stock, "U", amount)
    except ValueError as error:
        print(str(error))
    print(stock)
