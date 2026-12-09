class Reservoir:
    pass


reservoir = Reservoir()
reservoir.label, reservoir.stock = "C1", 50

print(reservoir.label)
try:
    print(reservoir.capacity)
except AttributeError as error:
    print(type(error).__name__, error.name)
