print(1 == 1.0 == True)
print(hash(1) == hash(1.0) == hash(True))
print(len({1, 1.0, True}))

first = ("A", 12)
second = ("A", 12)
print(first == second, hash(first) == hash(second))
print(len({first, second}))
lookup = {frozenset({"A", "B"}): "complete"}
print(lookup[frozenset({"B", "A"})])
