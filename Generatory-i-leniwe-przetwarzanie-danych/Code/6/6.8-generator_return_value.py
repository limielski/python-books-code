def child():
    yield "a"
    yield "b"
    return 2

g = child()
print(next(g))
print(next(g))

try:
    next(g)
except StopIteration as end:
    print("Koniec:", end.value)
