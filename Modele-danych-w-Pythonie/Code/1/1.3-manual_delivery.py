class Delivery:
    def __init__(self, code, count):
        self.code = code
        self.count = count

    def __repr__(self):
        return f"Delivery(code={self.code!r}, count={self.count!r})"


first = Delivery("A", 2)
second = Delivery("A", 2)
assert repr(first) == repr(second)
assert first is not second
assert first != second
assert first == first
print(repr(first), repr(second))
print("Te same dane:", vars(first) == vars(second))
print("Równe obiekty:", first == second)
