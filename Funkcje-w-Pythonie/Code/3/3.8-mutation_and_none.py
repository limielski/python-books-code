def add_reading(readings) -> None:
    readings.append(30)


measurements = [10, 20]
result = add_reading(measurements)
print(measurements)
print(result is None)
