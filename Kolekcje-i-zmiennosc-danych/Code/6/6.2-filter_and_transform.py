readings = [12, 0, 15, 0]
result = [value + 2 for value in readings if value > 0]
print(result)
print([value for value in readings if value > 20])
print([value + 2 for value in []])
print(readings)
