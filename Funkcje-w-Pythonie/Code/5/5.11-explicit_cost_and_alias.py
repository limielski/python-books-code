cost = 100


def record_costs(unit_cost):
    readings = []
    readings.append(unit_cost)
    readings.append(2 * unit_cost)
    return readings


first = record_costs(3)
alias = first
del first
second = record_costs(3)
print(alias, second)
print("Wspólny obiekt:", alias is second)
alias.append(9)
print(alias, second)
