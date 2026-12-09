readings = [12, 0, 15]
for position, value in enumerate(readings):
    if value != 0:
        print(position, value)
print(list(enumerate(readings, start=1)))
numbers = enumerate(readings, start=10)
print(next(numbers))
print(list(numbers))
