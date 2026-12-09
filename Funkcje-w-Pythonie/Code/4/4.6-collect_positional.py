def total(*readings: int) -> int:
    result = 0
    for reading in readings:
        result += reading
    return result


print(total())
print(total(4))
print(total(4, 6, 8))
