def record(value, readings=None):
    if readings is None:
        readings = []
    readings.append(value)
    return readings


own = []
first = record(10, own)
second = record(20, own)
third = record(30)
print(own)
print(first is second)
print(third)
