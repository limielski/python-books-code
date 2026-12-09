def difference(reading, threshold):
    return reading - threshold


def total(reading, threshold):
    return reading + threshold


def calculate(operation, reading, threshold):
    return operation(reading, threshold)


print(calculate(difference, 12, 10))
print(calculate(total, 12, 10))
