def total_minutes(durations: list[int]) -> int:
    return sum(durations)

durations: list[int] = [12, 8, 5]
assert total_minutes(durations) == 25
