def make_queue():
    return [{"id": "Z1", "ready": False}]


first = make_queue()
second = make_queue()
print(first == second, first is second, first[0] is second[0])

first.append({"id": "Z2", "ready": False})
first[0]["ready"] = True
print(first)
print(second)

partly_fixed = list(second)
partly_fixed[0]["ready"] = True
print(partly_fixed is second, partly_fixed[0] is second[0])
print(second)
