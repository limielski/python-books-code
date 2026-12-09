readings = [12, 15, 12]
cursor = iter(readings)
print(next(cursor))
print(next(cursor))
print(next(cursor))
print(next(cursor, None))
print(next(cursor, None))
print(readings)
