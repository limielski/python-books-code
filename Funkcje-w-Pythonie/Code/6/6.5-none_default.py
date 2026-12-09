def record(value, readings=None):
    if readings is None:
        readings = []
    readings.append(value)
    return readings


first = record(10)
second = record(20)
print(first)
print(second)
print(first is second)
