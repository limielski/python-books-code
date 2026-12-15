def record(value, readings=[]):
    readings.append(value)
    return readings


a = record(1)
b = record(2, [])
c = record(3)
print(a)
print(b)
print(c)
print(a is c)
