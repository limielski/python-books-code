a = [{"value": 12}]
b = a.copy()
b.append({"value": 15})
print(len(a), len(b), a[0] is b[0])
b[0]["value"] = 99
print(a, b)
b[0] = {"value": 18}
print(a, b, a[0] is b[0])
