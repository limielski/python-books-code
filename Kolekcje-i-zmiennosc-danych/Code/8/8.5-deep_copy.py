from copy import deepcopy

a = {"samples": [{"value": 12}]}
b = deepcopy(a)
print(a == b, a is b)
print(a["samples"] is b["samples"])
print(a["samples"][0] is b["samples"][0])
b["samples"][0]["value"] = 99
print(a, b)
