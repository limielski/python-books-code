from copy import deepcopy

record = {"value": 12}
a = [record, record]
b = deepcopy(a)
print(a[0] is a[1], b[0] is b[1])
print(a[0] is b[0])
b[0]["value"] = 99
print(a, b)
