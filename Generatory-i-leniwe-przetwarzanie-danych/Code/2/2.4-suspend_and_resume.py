def demo():
    print("START")
    yield 10
    print("PO WZNOWIENIU")
    yield 20
    print("KONIEC")

g = demo()
print("Utworzono")
print(next(g))
print(next(g))
print(next(g, "BRAK"))
