from itertools import zip_longest


missing = object()
stations = ["A", "B", "C"]
values = [12, None]

for station, value in zip_longest(stations, values, fillvalue=missing):
    if value is missing:
        print(station, "brak pomiaru")
    else:
        print(station, value)

for station, value in zip_longest(["A"], [12, 9], fillvalue=missing):
    if station is missing:
        print("brak oznaczenia", value)
    else:
        print(station, value)
