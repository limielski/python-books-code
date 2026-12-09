def margin(reading: int, threshold: int) -> int:
    return reading - threshold


print(margin(12, 10))
print(margin(10, 12))
print(margin(threshold=10, reading=12))
print(margin(12, threshold=10))
