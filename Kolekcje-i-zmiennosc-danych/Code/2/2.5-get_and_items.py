record = {"station": "A", "value": 0, "unit": "C"}
print(record.get("value", -1))
print(record.get("quality", "unknown"))
print(record.get("quality"))
print("quality" in record)

for key, value in record.items():
    print(f"{key}: {value}")
