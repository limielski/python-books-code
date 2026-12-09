class Reservoir:
    pass


first = Reservoir()
first.label, first.stock, first.capacity = "A1", 100, 120
second = Reservoir()
second.label, second.stock = "B1", 70

for reservoir in (first, second):
    print(reservoir.label, reservoir.stock, reservoir.capacity)
