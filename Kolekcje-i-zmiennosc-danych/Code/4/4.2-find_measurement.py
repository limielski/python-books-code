def find_first(records, station):
    for record in records:
        if record["station"] == station:
            return record
    return None


records = [
    {"station": "A", "value": 0},
    {"station": "B", "value": 15},
    {"station": "A", "value": 12},
]
print(find_first(records, "A"))
print(find_first(records, "C"))
print(find_first([], "A"))
assert find_first(records, "A") is records[0]
