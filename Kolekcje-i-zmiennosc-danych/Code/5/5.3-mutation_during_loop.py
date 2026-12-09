values = [0, 0, 12, 0]
for value in values:
    if value == 0:
        values.remove(value)
print(values)

values = [0, 0, 12, 0]
kept = []
for value in values:
    if value != 0:
        kept.append(value)
print(values, kept)
