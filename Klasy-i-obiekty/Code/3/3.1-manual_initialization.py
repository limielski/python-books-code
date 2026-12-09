class Reservoir:
    pass


first = Reservoir()
first.label, first.stock, first.capacity = "A1", 90, 120
second = Reservoir()
second.label, second.stock, second.capacity = "B1", 90, 120

for reservoir in (first, second):
    print(reservoir.label, reservoir.stock, reservoir.capacity)
