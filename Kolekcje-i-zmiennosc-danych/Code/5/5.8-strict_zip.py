def pair_readings(stations, values):
    if len(stations) != len(values):
        return None
    return list(zip(stations, values, strict=True))


print(pair_readings(["A", "B"], [12, 0]))
print(pair_readings(["A", "B"], [12]))
print(pair_readings([], []))
