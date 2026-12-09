def numbered(values):
    index = 1
    for value in values:
        yield index, value
        index += 1

g = numbered(["a", "b", "c"])
print(next(g))
print(next(g))
