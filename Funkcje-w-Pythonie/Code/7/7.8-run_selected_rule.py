def ordinary(units):
    print("Zwykła reguła dla", units)
    return max(0, units - 2)


def reduced(units):
    print("Ulgowa reguła dla", units)
    return max(0, units - 5)


def run(units, rule):
    return rule(units)


first = run(8, ordinary)
second = run(8, reduced)
combined = run(first, reduced)
unchanged = run(8, lambda units: units)
print(first, second, combined, unchanged)
