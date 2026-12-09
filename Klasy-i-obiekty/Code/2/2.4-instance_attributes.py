class Reservoir:
    pass


first = Reservoir()
first.label = "A1"
first.stock = 100
first.capacity = 120

print(first.label, first.stock, first.capacity)
first.stock = 85
print(first.stock)
