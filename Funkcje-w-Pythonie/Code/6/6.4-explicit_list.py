def record(value, readings=[]):
    readings.append(value)
    return readings


first = record(10)
own = []
second = record(20, own)
third = record(30)
print(first)
print(second)
print(first is third)
print(second is own)
