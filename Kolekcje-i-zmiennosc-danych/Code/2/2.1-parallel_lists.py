stations = ["A", "B", "C"]
readings = [12, 15, 12]

print(stations[1], readings[1])
stations.pop(0)
print(stations[1], readings[1])
print(len(stations), len(readings))
