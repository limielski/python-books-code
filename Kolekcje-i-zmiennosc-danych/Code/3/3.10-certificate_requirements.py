def inspect(required, received):
    missing = required - received
    return missing, required <= received


required = frozenset({"A", "B"})
for received in (set(), {"A"}, {"A", "B"}, {"A", "B", "X"}):
    missing, complete = inspect(required, received)
    print(sorted(received), sorted(missing), complete)

missing, complete = inspect(required, {"A"})
print(type(missing).__name__)
print(sorted(required))
