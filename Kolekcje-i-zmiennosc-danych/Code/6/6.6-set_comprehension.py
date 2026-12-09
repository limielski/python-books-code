records = [("A", 12), ("B", 0), ("A", 18), ("C", 12)]
stations = {station for station, value in records if value > 0}
values = {value for _, value in records if value > 0}
print(sorted(stations))
print(sorted(values))
print(len(stations), len(values))
print(type({x for x in []}).__name__, type({}).__name__)
