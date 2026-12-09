rate = 3


def inspect_rate():
    rate = 4
    first = locals()
    rate = 7
    second = locals()
    first["rate"] = 20
    print(first["rate"], second["rate"], rate)
    print(first is second)


inspect_rate()
print(globals()["rate"])
