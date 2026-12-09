records = [("A", 12), ("B", 15), ("A", 18)]
latest = {station: value for station, value in records}
positions = {index: value
             for index, (_, value) in enumerate(records)}
print(latest)
print(positions)
print({station: value + 2 for station, value in latest.items()})
print(records)
