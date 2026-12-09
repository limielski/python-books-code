def difference(reading, threshold):
    return reading - threshold


def double(value):
    return 2 * value


print(callable(difference))
print(callable(double))
print(callable(difference(12, 10)))
print(callable(10))
