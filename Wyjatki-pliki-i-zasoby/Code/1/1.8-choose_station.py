def choose_station(text, stations):
    try:
        number = int(text)
    except ValueError:
        return "błędny numer", None

    if not 1 <= number <= len(stations):
        return "poza zakresem", None
    return "wybrano", stations[number - 1]


stations = ["M1", "M2", "M3"]
for text in ("1", "3", "0", "4", "", "drugi", "  +2  "):
    print(repr(text), choose_station(text, stations))

print(choose_station("1", []))
print(stations)
