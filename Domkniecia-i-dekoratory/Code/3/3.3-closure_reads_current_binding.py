def make_multiplier():
    factor = 2

    def multiply(value):
        return value * factor

    factor = 3
    return multiply


triple = make_multiplier()
print(triple(4))
