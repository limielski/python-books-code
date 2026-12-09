class Reservoir:
    pass


first = Reservoir()
first.stock = 100
second = Reservoir()
second.stock = 100

print(first.stock == second.stock, first is second, first == second)
second.stock -= 20
print(first.stock, second.stock)
alias = second
alias.stock += 5
print(first.stock, second.stock, alias is second)
