def difference(reading, threshold):
    return reading - threshold


def total(reading, threshold):
    return reading + threshold


def choose(use_difference):
    if use_difference:
        return difference
    return total


operation = choose(True)
print(operation is difference)
print(operation(12, 10))
print(choose(False)(12, 10))
