a = [12, 15]
b = a
a.append(18)
print(a, b)
a = [99]
print(a, b)
print(a is b)
b.clear()
print(a, b)
