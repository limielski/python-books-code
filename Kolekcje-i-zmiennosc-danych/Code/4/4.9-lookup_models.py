records = [("A", 12), ("B", 15), ("A", 18)]
latest = {}
visited = set()
for station, value in records:
    latest[station] = value
    visited.add(station)

print(records)
print(latest)
print(sorted(visited))
print(latest.get("A"), latest.get("C"))
assert len(records) == 3 and len(latest) == 2
