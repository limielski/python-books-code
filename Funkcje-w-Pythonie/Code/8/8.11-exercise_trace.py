def double(value):
    return 2 * value


def increment(value):
    return value + 1


def first(value):
    return increment(double(value))


def second(value):
    return double(increment(value))


print(first(3))
print(second(3))
