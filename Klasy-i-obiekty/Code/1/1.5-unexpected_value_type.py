def withdraw(record, amount):
    record["stock"] -= amount


for stock in ("70", 5):
    record = {"label": "B1", "stock": stock, "capacity": 120}
    try:
        withdraw(record, 10)
    except TypeError as error:
        print(type(error).__name__)
    print(repr(record["stock"]))
