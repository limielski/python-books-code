standard = 10


def margin(reading: int, threshold: int = standard) -> int:
    return reading - threshold


standard = 15
print(margin(12))
print(margin(12, threshold=standard))
print(margin(12))
