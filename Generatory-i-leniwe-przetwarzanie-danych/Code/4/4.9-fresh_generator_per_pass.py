def get_readings():
    yield 12
    yield 14
    yield 16

count = sum(1 for _ in get_readings())
total = sum(get_readings())
print(count, total)
