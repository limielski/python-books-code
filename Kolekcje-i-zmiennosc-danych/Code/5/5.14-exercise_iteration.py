values = [12, 0, 15, 0]
selected = []
for index, value in enumerate(values):
    if value != 0:
        selected.append((index, value))
assert selected == [(0, 12), (2, 15)]
assert values == [12, 0, 15, 0]
print(selected)
