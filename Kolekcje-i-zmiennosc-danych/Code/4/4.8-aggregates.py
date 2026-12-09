readings = [12, 15, 12, 0]
print(len(readings), sum(readings))
print(min(readings), max(readings))
print(sum([]), min([], default=None))
print(max([], default=None))


def by_value(record):
    return record[1]


records = [("A", 12), ("B", 15), ("C", 15)]
print(max(records, key=by_value, default=None))
