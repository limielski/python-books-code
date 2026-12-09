threshold = 10


def difference(reading):
    return reading - threshold


def trial():
    threshold = 20
    print(difference(12))
    print(threshold)


trial()
