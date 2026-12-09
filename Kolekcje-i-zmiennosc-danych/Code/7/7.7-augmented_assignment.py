a = [12, 15]
b = a
a += [18]
print(a is b, b)
a = a + [20]
print(a is b, a, b)

number = 12
old = number
number += 3
print(number, old)
