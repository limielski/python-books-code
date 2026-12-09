def average_temperature():
    measurements = [18, 20, 22]
    return sum(measurements) / len(measurements)


def maximum_temperature():
    measurements = [18, 20, 22]
    return max(measurements)


print("START średnia")
print("Wynik:", average_temperature())
print("KONIEC średnia")

print("START maksimum")
print("Wynik:", maximum_temperature())
print("KONIEC maksimum")
