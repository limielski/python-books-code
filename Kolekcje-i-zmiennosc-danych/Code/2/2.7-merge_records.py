base = {"unit": "C", "value": 0}
measured = {"station": "B", "value": 15}
record = {**base, **measured}
reverse = {**measured, **base}

print(record)
print(reverse)
print(base)
print({"value": 12, "value": 15})
