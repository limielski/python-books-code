from copy import copy

a = [[12], [15]]
for b in (a.copy(), a[:], list(a), copy(a)):
    print(a == b, a is b, a[0] is b[0])
