stations = ["A", "B", "C"]
values = [12, 15]
pairs = zip(stations, values)
print(list(pairs))
print(list(pairs))
print(stations, values)
for station, value in zip(stations, [12, 15, 0], strict=True):
    print(station, value)
