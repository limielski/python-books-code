def ticket_total(price, discounted):
    if type(price) is not int:
        raise TypeError("price must be an integer")
    if price < 0:
        raise ValueError("negative price")
    if type(discounted) is not bool:
        raise TypeError("discounted must be boolean")
    if discounted:
        return price * 80 // 100
    return price


assert ticket_total(1001, False) == 1001
assert ticket_total(1001, True) == 800
