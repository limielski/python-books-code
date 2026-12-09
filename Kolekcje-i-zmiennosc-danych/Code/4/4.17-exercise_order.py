def by_value(record):
    return record[1]


records = [("A", 8), ("B", 3), ("C", 8)]
ranking = sorted(records, key=by_value, reverse=True)
assert ranking == [("A", 8), ("C", 8), ("B", 3)]
assert records == [("A", 8), ("B", 3), ("C", 8)]
assert max(records, key=by_value) == ("A", 8)
print(ranking)
