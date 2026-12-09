first = [2, 4]
second = [2, 4]
alias = first

assert type(first) is list
assert first == second and first is not second
assert alias is first and id(alias) == id(first)
assert id(first) != id(second)

print("Klasa:", type(first).__name__)
print("Równe listy, ta sama instancja:", first == second, first is second)
print("Alias tej samej listy:", alias is first)
