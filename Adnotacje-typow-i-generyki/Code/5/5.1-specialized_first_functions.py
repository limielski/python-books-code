def first_temperature(values: list[int]) -> int | None:
    if not values:
        return None
    return values[0]


def first_station(values: list[str]) -> str | None:
    if not values:
        return None
    return values[0]


temperatures = [18, 21, 19]
stations = ["A", "B"]
print(first_temperature(temperatures))
print(first_station(stations))
