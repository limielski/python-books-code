class Reservoir:
    pass


first = Reservoir()
second = Reservoir()
alias = first

print(first is second)
print(first is alias)
print(type(first) is Reservoir, type(second) is Reservoir)
print(type(Reservoir) is type)
