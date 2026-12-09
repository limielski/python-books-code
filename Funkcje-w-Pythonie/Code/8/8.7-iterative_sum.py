def total_recursive(n):
    if n == 0:
        return 0
    return n + total_recursive(n - 1)


def total_iterative(n):
    result = 0
    for value in range(1, n + 1):
        result += value
    return result


for n in range(6):
    a = total_recursive(n)
    b = total_iterative(n)
    print(n, a, b)
    assert a == b
