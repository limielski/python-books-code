def reserve(energy: int, /, *, cost: int = 3) -> int:
    if energy < cost:
        return energy
    return energy - cost


print(reserve(6))
print(reserve(6, cost=2))
print(reserve(2))
print(reserve(3))
