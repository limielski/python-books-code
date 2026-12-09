from copy import deepcopy

record = {"values": [12]}
a = [record, record]
b = a.copy()
c = deepcopy(a)
b[0]["values"].append(15)
c[1]["values"].append(18)
print(a, b, c)
print(a[0] is b[0], c[0] is c[1], a[0] is c[0])
