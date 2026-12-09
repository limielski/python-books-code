def describe(record):
    station, value = record
    return f"{station}: {value}"


records = [("A", 12), ("B", 0), ("A", 15)]
report = [describe(record) for record in records if record[1] > 0]
print(report)
print(records)
