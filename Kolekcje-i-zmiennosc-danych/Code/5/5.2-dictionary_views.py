latest = {"B": 15, "A": 0}
print(list(latest))
print(list(latest.values()))
for station, value in latest.items():
    print(station, value)
view = latest.keys()
snapshot = list(view)
latest["C"] = 12
print(list(view))
print(snapshot)
