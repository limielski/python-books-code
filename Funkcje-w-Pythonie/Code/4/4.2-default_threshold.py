def margin(reading: int, threshold: int = 10) -> int:
    return reading - threshold


print(margin(12))
print(margin(12, 15))
print(margin(reading=12, threshold=8))
print(margin(12))
