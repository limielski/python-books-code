def withdraw(record, amount):
    record["stock"] -= amount


def refill(record, amount):
    record["stock"] += amount


def show_status(record):
    return f"{record['label']}: {record['stock']}/{record['capacity']}"


first = {"label": "A1", "stock": 100, "capacity": 120}
second = {"label": "B1", "stock": 70, "capacity": 120}
withdraw(first, 15)
refill(second, 5)
print(show_status(first))
print(show_status(second))
