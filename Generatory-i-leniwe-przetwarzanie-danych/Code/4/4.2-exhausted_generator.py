def get_readings():
    for value in (12, 14, 16):
        yield value

readings = get_readings()
count = sum(1 for _ in readings)
total = sum(readings)
print(count, total)
