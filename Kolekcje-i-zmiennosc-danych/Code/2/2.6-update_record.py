record = {"station": "A", "value": 12, "unit": "C"}
record["value"] = 13
record["quality"] = "verified"
print(record)

result = record.update({"value": 14, "unit": "C"})
print(result)
print(record)

quality = record.pop("quality")
print(quality)
del record["unit"]
print(record)
