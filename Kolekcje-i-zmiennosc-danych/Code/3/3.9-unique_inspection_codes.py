def register(registry, code):
    if code in registry:
        return False
    registry.add(code)
    return True


first = set()
second = set()
print(register(first, "C-1"))
print(register(first, "C-1"))
print(register(first, "c-1"))
print(register(second, "C-1"))
print(sorted(first))
print(sorted(second))
