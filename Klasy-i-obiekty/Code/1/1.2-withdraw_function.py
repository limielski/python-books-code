def withdraw(record, amount):
    record["stock"] -= amount


first = {"label": "A1", "stock": 100, "capacity": 120}
result = withdraw(first, 15)
print(first["stock"])
print(result)
