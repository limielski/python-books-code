batches = [("A", [12, 12]), ("B", []), ("C", [9])]
updates = [{"A": 12, "B": 9}, {"A": 15}, {"C": 8}]

readings = []
distinct = set()
for station, batch in batches:
    if station != "B":
        readings.extend(batch)
        distinct.update(batch)

newest = {}
for update in updates:
    newest.update(update)

print(readings)
print(sorted(distinct))
print(newest)
