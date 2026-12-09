a = [12, 15]
alias = a
b = a.copy()
print(a == b, a is b, a is alias)
b.append(18)
b[0] = 99
print(a, b)
