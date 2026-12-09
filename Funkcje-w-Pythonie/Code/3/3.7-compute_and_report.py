def difference(reading: int) -> int:
    return reading - 10


def report(label: str, result: int) -> None:
    print(f"{label}: {result}")


result = difference(12)
report("Różnica", result)
report("Zapas", result)
assert result == 2
