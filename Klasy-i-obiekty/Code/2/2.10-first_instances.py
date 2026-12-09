class Reservoir:
    pass


first = Reservoir()
first.label, first.stock, first.capacity = "A1", 90, 120
second = Reservoir()
second.label, second.stock, second.capacity = "B1", 90, 120
third = Reservoir()
third.label, third.stock, third.capacity = "C1", 50, 80

second.stock -= 10
for reservoir in (first, second, third):
    print(reservoir.label, reservoir.stock, reservoir.capacity)

assert first.stock == 90
assert second.stock == 80
assert third.stock == 50
