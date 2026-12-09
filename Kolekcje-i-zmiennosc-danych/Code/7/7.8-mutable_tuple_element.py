readings = [12, 15]
record = ("A", readings)
alias = record
readings.append(18)
print(record)
print(record is alias, record[1] is readings)
readings = [99]
print(record, readings)
