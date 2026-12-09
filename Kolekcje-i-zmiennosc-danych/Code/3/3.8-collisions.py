a, b = -1, -2
print(a == b)
print(hash(a) == hash(b))
print(len({a, b}))
records = {a: "first", b: "second"}
print(records[a], records[b])

for number in [1, 5, 2, 6]:
    print(number, number % 4)
