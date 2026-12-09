def adjust(raw):
    return raw + 2


def north(raw):
    return adjust(raw)


def south(raw):
    return adjust(raw)


print("North:", north(10))
print("South:", south(20))
