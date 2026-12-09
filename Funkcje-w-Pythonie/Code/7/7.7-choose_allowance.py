def ordinary(units):
    return max(0, units - 2)


def reduced(units):
    return max(0, units - 5)


special = True
if special:
    rule = reduced
else:
    rule = ordinary

print("Wybrano regułę ulgową:", rule is reduced)
print("Jedna sztuka:", ordinary(1), reduced(1))
print("Osiem sztuk:", ordinary(8), reduced(8))
print("Wynik wybranej reguły:", rule(8))
