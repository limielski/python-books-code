def total(n):
    if n == 0:
        return 0
    return n + total(n - 1)


print(total(0))
print(total(1))
print(total(3))
print(total(5))
