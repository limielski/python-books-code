def calculate(operation, reading, threshold):
    return operation(reading, threshold)


def difference(reading, threshold):
    return reading - threshold


print(calculate(difference, 12, 10))
print(calculate(lambda r, t: r - t, 12, 10))
print(calculate(lambda r, t: r + t, 12, 10))
