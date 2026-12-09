readings = [12, 15, 12]
for value in readings:
    print(value)
for station, value in [("A", 12), ("B", 15)]:
    print(station, value)
for station in sorted({"B", "A"}):
    print(station)
