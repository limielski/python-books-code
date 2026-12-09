required = frozenset(["A", "B", "A"])
found = {"A"}
print(sorted(required), len(required))
print(required == {"A", "B"})
snapshot = frozenset(found)
found.add("B")
print(sorted(snapshot), sorted(found))
print(sorted(required - found))
