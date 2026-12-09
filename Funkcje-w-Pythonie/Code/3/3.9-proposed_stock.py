def stock_after(stock, requested, authorized):
    if not authorized:
        return stock
    if requested > stock:
        return stock
    return stock - requested


print(stock_after(6, 3, False))
print(stock_after(6, 0, True))
print(stock_after(6, 7, True))
print(stock_after(6, 6, True))
print(stock_after(6, 3, True))
print(stock_after(0, 1, True))

stock = 6
stock_after(stock, 3, True)
print("Po wywołaniu bez przypisania:", stock)
stock = stock_after(stock, 3, True)
print("Po przypisaniu:", stock)
