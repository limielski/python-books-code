a = [12, 15]
b = a
c = [12, 15]
identifier = id(a)
print(id(a) == id(b), id(a) == id(c))
a.append(18)
print(id(a) == identifier)
a = []
print(id(b) == identifier, id(a) == identifier)
