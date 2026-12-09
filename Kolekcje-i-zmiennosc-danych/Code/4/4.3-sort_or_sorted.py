readings = [15, 12, 18, 12]
ordered = sorted(readings)
print(readings, ordered)
print(sorted(readings, reverse=True))
print(sorted(("B", "A", "C")))
result = readings.sort()
print(result, readings)
assert ordered is not readings
