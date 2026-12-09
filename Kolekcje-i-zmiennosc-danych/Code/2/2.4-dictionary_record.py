record = {"station": "A", "value": 12, "unit": "C"}
print(record["value"])
print(len(record))
print("value" in record)
print(12 in record)

other = {"unit": "C", "value": 12, "station": "A"}
print(record == other)
print(list(record))
print(list(other))
