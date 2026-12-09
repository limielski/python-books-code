records = [("A", 8), ("B", 0), ("A", 3)]
rows = [(i, name, value) for i, (name, value) in enumerate(records)
        if value > 0]
powers = {i: value for i, _, value in rows}
names = {name for _, name, _ in rows}
assert rows == [(0, "A", 8), (2, "A", 3)]
assert powers == {0: 8, 2: 3}
assert names == {"A"}
print(rows)
print(powers)
print(sorted(names))
