data = [10, 20]
stream = (value for value in data)

print(next(stream))
data[1] = 99
print(next(stream))
