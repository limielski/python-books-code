def remaining(reserve: int, cost: int) -> int:
    if reserve < cost:
        return reserve
    return reserve - cost


energy = 6
result = remaining(energy, 3)
print(result, energy)
energy = remaining(energy, 3)
print(energy)
print(remaining(energy, 4))
