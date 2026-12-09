def squares(values):
    for value in values:
        yield value * value

g = squares([2, 4, 6])
print(next(g))
print(next(g))
print(next(g))
