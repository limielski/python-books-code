def difference(reading, threshold):
    return reading - threshold


def total(reading, threshold):
    return reading + threshold


operation = difference
saved = operation
operation = total
print(operation(12, 10))
print(saved(12, 10))
print(saved is difference)
