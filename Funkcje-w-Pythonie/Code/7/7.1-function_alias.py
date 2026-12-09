def difference(reading, threshold):
    return reading - threshold


operation = difference
print(operation is difference)
print(operation(12, 10))
print(difference(8, 10))
