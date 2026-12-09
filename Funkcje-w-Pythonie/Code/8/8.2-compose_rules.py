def shortage(reading, threshold):
    return max(0, threshold - reading)


def cost(missing, unit_cost):
    return missing * unit_cost


def inspection_cost(reading, threshold, unit_cost):
    missing = shortage(reading, threshold)
    return cost(missing, unit_cost)


print(inspection_cost(8, 10, 3))
print(inspection_cost(12, 10, 3))
