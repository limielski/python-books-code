from collections import defaultdict


readings = [("A", 12), ("B", 9), ("A", 12)]
manual = {}
for station, value in readings:
    if station not in manual:
        manual[station] = []
    manual[station].append(value)

grouped = defaultdict(list)
for station, value in readings:
    grouped[station].append(value)

print(dict(grouped) == manual, dict(grouped))
print("get:", grouped.get("C"), sorted(grouped))
print("indeks:", grouped["C"], sorted(grouped))
