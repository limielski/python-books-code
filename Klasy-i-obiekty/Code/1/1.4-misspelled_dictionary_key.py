def report(record):
    return record["label"], record["stock"]


reservoir = {"label": "C1", "stoc": 40, "capacity": 120}
print("Utworzono rekord:", reservoir)
try:
    print(report(reservoir))
except KeyError as error:
    print(type(error).__name__, error.args[0])
