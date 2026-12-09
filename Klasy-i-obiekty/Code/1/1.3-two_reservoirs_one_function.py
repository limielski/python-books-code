def withdraw(record, amount):
    record["stock"] -= amount


first = {"label": "A1", "stock": 100, "capacity": 120}
second = {"label": "B1", "stock": 70, "capacity": 120}
alias = first
withdraw(first, 15)
print(first["stock"], second["stock"])
print(alias is first, alias["stock"])
