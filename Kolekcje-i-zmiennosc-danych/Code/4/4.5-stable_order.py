def by_value(record):
    return record[1]


def by_value_then_name(record):
    return (record[1], record[0])


records = [("C", 15), ("B", 12), ("A", 15)]
print(sorted(records, key=by_value, reverse=True))
print(sorted(records, key=by_value_then_name))
