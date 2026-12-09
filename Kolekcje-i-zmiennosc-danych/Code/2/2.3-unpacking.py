record = ("A", 12, "C")
station, *details = record
print(station, details)

new_record = (*record, "verified")
print(new_record)
print([*record, "verified"])


def report(station, value, unit):
    print(f"{station}: {value} {unit}")


report(*record)
