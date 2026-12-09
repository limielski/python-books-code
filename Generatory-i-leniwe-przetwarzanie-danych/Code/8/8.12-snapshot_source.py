data = [10, 20]
snapshot = tuple(data)
stream = (value for value in snapshot)

print(next(stream))
data[1] = 99
print(next(stream))
