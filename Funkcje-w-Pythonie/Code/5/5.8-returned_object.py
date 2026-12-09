def make_readings() -> list:
    readings = [10, 20]
    return readings


first = make_readings()
second = make_readings()
first.append(30)
print(first)
print(second)
print(first is second)
