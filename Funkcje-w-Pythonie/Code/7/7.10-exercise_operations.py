def increase(value):
    return value + 1


def decrease(value):
    return value - 1


def apply(operation, value):
    return operation(value)


chosen = increase
saved = chosen
chosen = decrease
print(apply(saved, 10))
print(apply(chosen, 10))
print(saved is increase)
