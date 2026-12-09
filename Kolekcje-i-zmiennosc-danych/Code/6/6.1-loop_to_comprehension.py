readings = [12, 15, 12]
corrected = []
for value in readings:
    corrected.append(value + 2)

compact = [value + 2 for value in readings]
print(corrected)
print(compact)
print(readings)
assert corrected == compact and corrected is not compact
