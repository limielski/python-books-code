def total(n):
    print("wejście", n)
    if n == 0:
        print("powrót", n, 0)
        return 0
    result = n + total(n - 1)
    print("powrót", n, result)
    return result


print("wynik", total(3))
