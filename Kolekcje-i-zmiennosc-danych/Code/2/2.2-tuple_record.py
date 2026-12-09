record = ("A", 12, "C")
print(record[0], record[1])
station, value, unit = record
print(station, value, unit)

single = ("A",)
print(single, len(single))
print(type(("A")))

records = [record, ("B", 15, "C")]
records[0] = ("A", 13, "C")
print(records)
print(record)
