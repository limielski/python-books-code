class Odczyt:
    def __init__(self, czujnik, mv):
        self.czujnik = czujnik
        self.mv = mv

    def __str__(self):
        return f"{self.czujnik}: {self.mv} mV"

    def __repr__(self):
        return f"Odczyt(czujnik={self.czujnik!r}, mv={self.mv!r})"


pierwszy = Odczyt("A1", 42)
drugi = Odczyt("B1", 0)
seria = [pierwszy, drugi]
migawka = str(pierwszy)

print("Panel:")
for odczyt in seria:
    print(odczyt)
print("Diagnoza:", repr(seria))
pierwszy.mv = 43
print("Migawka:", migawka)
print("Bieżący odczyt:", seria[0])
print("Diagnoza po zmianie:", repr(seria))
print("Ten sam obiekt:", seria[0] is pierwszy)
