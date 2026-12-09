def convert(value):
    print(f"Przeliczam: {value}")
    return value * 10

readings = [2, 4, 6, 8, 10]
results = [convert(value) for value in readings]
print(results[:3])
