first = {"A", "B", "C"}
second = {"B", "C", "D"}
required = frozenset({"A", "D"})
seen = first | second

assert first & second == {"B", "C"}
assert first ^ second == {"A", "D"}
assert required <= seen
assert first == {"A", "B", "C"}
print(sorted(seen))
print(sorted(required - first))
