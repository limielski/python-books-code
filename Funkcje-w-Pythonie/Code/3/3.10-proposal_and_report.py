def stock_after(stock, requested, authorized):
    if not authorized or requested > stock:
        return stock
    return stock - requested


def report(before, proposed):
    print(f"Zapas przed: {before}, proponowany: {proposed}.")


def compute_and_print(stock, requested, authorized):
    proposed = stock_after(stock, requested, authorized)
    report(stock, proposed)
    return proposed


stock = 6
compute_and_print(stock, 3, True)

proposed = stock_after(stock, 3, True)
reserved = 4
if proposed < reserved:
    print("Zapas pozostał bez zmian:", stock)
else:
    stock = proposed
    report(6, stock)
