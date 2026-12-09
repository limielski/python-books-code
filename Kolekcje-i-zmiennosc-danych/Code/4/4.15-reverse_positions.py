readings = [3, 8, 2]

iterator = reversed(readings)
print(list(iterator), list(iterator))
print(readings[::-1], readings)
print(sorted(readings, reverse=True))

result = readings.reverse()
print(readings, result)
