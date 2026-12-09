from copy import deepcopy

a = []
a.append(a)
b = deepcopy(a)
print(a[0] is a, b[0] is b)
print(a is b, a[0] is b[0])
