visits = ["B", "A", "B", "C"]
visited = set(visits)
measurements = {"A": 12, "B": 0}
print("B" in visits, "D" in visits)
print(visits.count("B"))
print("B" in visited, len(visited))
print("B" in measurements, 0 in measurements)
print(measurements.get("B"), measurements.get("D"))
