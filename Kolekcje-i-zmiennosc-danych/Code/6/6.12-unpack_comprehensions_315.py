batches = [("A", [12, 12]), ("B", []), ("C", [9])]
updates = [{"A": 12, "B": 9}, {"A": 15}, {"C": 8}]

readings = [*batch for station, batch in batches if station != "B"]
distinct = {*batch for station, batch in batches if station != "B"}
newest = {**update for update in updates}

print(readings)
print(sorted(distinct))
print(newest)
