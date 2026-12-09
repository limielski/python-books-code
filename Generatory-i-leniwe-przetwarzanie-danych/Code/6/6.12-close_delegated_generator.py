def child():
    try:
        yield "a"
        yield "b"
    finally:
        print("Zamknięcie źródła")

def parent():
    yield from child()

g = parent()
print(next(g))
g.close()
