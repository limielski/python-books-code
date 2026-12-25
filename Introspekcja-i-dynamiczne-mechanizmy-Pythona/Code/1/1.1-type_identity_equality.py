def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 1.1")


first = [2, 4]
second = [2, 4]
alias = first

check(type(first) is list)
check(first == second and first is not second)
check(alias is first and id(alias) == id(first))
check(id(first) != id(second))

print("Klasa:", type(first).__name__)
print("Równe listy, ta sama instancja:", first == second, first is second)
print("Alias tej samej listy:", alias is first)
