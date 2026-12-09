measurements: list[int | None] = [12, None, 5]

def sum_available(values: list[int | None]) -> int:
    total = 0
    for value in values:
        if value is not None:
            total += value
    return total

assert sum_available(measurements) == 17
