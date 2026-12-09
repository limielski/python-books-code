def record(value, readings=None):
    if not readings:
        readings = []
    readings.append(value)
    return readings


own = []
result = record(10, own)
print(own)
print(result)
print(own is result)
