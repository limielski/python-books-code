required = {"A", "B"}
found = {"A", "B", "X"}
print(required <= found)
print(required < found)
print(found >= required)
print(required == found)
print(required <= required, required < required)
print(required.isdisjoint({"X"}))
print(set() <= found)
found.difference_update({"B"})
print(sorted(found))
print(required <= found)
