def margin(*, reading: int, threshold: int = 10) -> int:
    return reading - threshold


print(margin(reading=12))
print(margin(threshold=15, reading=12))
