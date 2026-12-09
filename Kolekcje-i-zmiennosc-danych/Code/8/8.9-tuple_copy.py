from copy import copy, deepcopy

a = ("A", [12, 15])
b = copy(a)
c = deepcopy(a)
print(a[1] is b[1], a[1] is c[1])
c[1].append(18)
print(a, c)
