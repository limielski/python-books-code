def difference(reading: int) -> int:
    return reading - 10


first = difference(12)
second = difference(8)
print(first, second)
print(difference(15) * 2)

if difference(10) == 0:
    print("Na granicy")
