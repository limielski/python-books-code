def shortage(reading, threshold):
    return max(0, threshold - reading)


def cost(missing, unit_cost):
    return missing * unit_cost


def inspection_cost(reading, threshold, unit_cost):
    return cost(shortage(reading, threshold), unit_cost)


assert shortage(8, 10) == 2
assert shortage(10, 10) == 0
assert shortage(12, 10) == 0
assert cost(2, 3) == 6
assert cost(0, 3) == 0
assert inspection_cost(8, 10, 3) == 6
assert inspection_cost(10, 10, 3) == 0
assert inspection_cost(8, 10, 0) == 0
print("Sprawdzenia: OK")
