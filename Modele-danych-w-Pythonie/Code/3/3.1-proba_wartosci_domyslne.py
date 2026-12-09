class Buffer:
    items = []

a = Buffer()
b = Buffer()
a.items.append("próbka")
print(b.items)
print(a.items is b.items)
