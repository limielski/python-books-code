def by_value(record):
    return record["value"]


records = [
    {"station": "B", "value": 15},
    {"station": "A", "value": 12},
    {"station": "C", "value": 15},
]
ordered = sorted(records, key=by_value)
for record in ordered:
    print(record["station"], record["value"])
print(records[0]["station"])
assert ordered[1] is records[0]
