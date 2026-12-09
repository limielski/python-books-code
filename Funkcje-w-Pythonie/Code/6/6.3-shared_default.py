def record(value, readings=[]):
    readings.append(value)
    return readings


first = record(10)
print(first)
second = record(20)
print(second)
print(first)
print(first is second)
