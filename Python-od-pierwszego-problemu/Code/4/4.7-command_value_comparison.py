text = " 2 "
print("Przed:", text == "2")
clean = text.strip()
print("Po:", clean == "2")
print("Typ liczby:", type(int(clean)))
print("02 to ta sama liczba:", int("02") == int(clean))
print("02 to ten sam napis:", "02" == clean)
