record = {"station": "A", "value": 12}
a = [record]
b = a
c = [record]
assert a is b and a is not c
b.append({"station": "B", "value": 15})
c[0]["value"] = 18
assert len(a) == 2 and len(c) == 1
assert a[0] is c[0] and a[0]["value"] == 18
del b
print(a)
print(c)
