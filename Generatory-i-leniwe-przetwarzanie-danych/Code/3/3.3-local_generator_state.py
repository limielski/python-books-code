def numbered(values):
    number = 1
    for value in values:
        yield number, value
        number += 1

g = numbered(["a", "b", "c"])
print(next(g))
print(next(g))
print(next(g))
