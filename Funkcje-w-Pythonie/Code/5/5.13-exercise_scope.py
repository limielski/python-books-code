threshold = 10


def difference(reading):
    return reading - threshold


def trial():
    threshold = 20
    result = difference(12)
    return result


print(trial())
print(threshold)
