a = [12, 15]
b = [12, 15]
c = a
print(a == b, a is b)
print(a == c, a is c)
b.append(18)
print(a == b, a is b)
print(a is not b)
