class Reservoir:
    pass


reservoir = Reservoir()
reservoir.label = "C1"

try:
    print(reservoir.stock)
except AttributeError as error:
    print(type(error).__name__, error.name, error.obj is reservoir)

print("Przed przypisaniem:", hasattr(reservoir, "stock"))
reservoir.stock = None
print("Po przypisaniu:", hasattr(reservoir, "stock"), reservoir.stock)
