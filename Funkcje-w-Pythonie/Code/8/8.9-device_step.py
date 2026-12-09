def use(energy, cost):
    return max(0, energy - cost)


def recharge(energy, added, capacity):
    print("Uzupełnienie z poziomu", energy)
    return min(capacity, energy + added)


def step(energy, cost, added, capacity):
    after_use = use(energy, cost)
    print("Po zużyciu:", after_use)
    if after_use == 0:
        return 0
    return recharge(after_use, added, capacity)


print("Wynik:", step(4, 3, 2, 6))
print("Wynik:", step(3, 3, 2, 6))
print("Wynik:", step(6, 1, 3, 6))
