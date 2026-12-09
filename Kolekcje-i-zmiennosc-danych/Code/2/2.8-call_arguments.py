def report(station, value, *, unit="C"):
    print(f"{station}: {value} {unit}")


record = ("A", 12)
options = {"unit": "C"}
report(*record, **options)

data = {"station": "B", "value": 15}
report(**data, **options)

first = {"station": "B", "value": 0}
second = {"value": 15}
report(**{**first, **second})
