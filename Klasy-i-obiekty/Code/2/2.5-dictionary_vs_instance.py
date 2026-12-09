class Reservoir:
    pass


record = {"label": "A1", "stock": 85}
reservoir = Reservoir()
reservoir.label = "A1"
reservoir.stock = 85

print(record["stock"], reservoir.stock)
print(type(record).__name__, type(reservoir).__name__)
