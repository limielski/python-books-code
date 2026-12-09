def margin(reading: int, threshold: int) -> int:
    return reading - threshold


values = (12, 10)
options = {"threshold": 10, "reading": 12}
print(margin(*values))
print(margin(**options))
