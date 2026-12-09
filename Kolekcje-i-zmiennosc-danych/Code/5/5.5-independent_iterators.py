readings = [12, 15, 18]
a = iter(readings)
b = iter(readings)
print(a is b, iter(a) is a)
print(next(a), next(a), next(b))
for value in a:
    print("a:", value)
print(list(a))
print(list(b))
print(list(readings))
