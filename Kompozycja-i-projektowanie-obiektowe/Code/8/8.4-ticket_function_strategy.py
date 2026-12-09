def full_price(price):
    return price


def discounted_price(price):
    return price * 80 // 100


def calculate_with(price, rule):
    if type(price) is not int:
        raise TypeError("price must be an integer")
    if price < 0:
        raise ValueError("negative price")
    total = rule(price)
    if type(total) is not int or total < 0:
        raise ValueError("invalid total")
    return total


assert calculate_with(1001, full_price) == 1001
assert calculate_with(1001, discounted_price) == 800
