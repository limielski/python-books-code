def cycle(pending, stock, capacity):
    if pending == 0 or stock == 0:
        return pending, stock

    served = min(pending, stock, capacity)
    pending -= served
    stock -= served

    if pending == 0 or stock == 0:
        return pending, stock

    print("Uzupełnienie przy stanie", stock)
    return pending, min(6, stock + 1)


print(cycle(7, 4, 3))
print(cycle(4, 2, 3))
print(cycle(3, 6, 3))
print(cycle(0, 4, 3))
print(cycle(2, 0, 3))
