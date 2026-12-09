a = [12, 15]
b = a
del a
print(b)
record = b
holder = {"history": b}
del holder["history"]
print(holder, record)
del b[0]
print(record)
b.clear()
print(record, b is record)
