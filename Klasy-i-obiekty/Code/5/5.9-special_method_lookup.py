class Odczyt:
    def __init__(self, czujnik, mv):
        self.czujnik = czujnik
        self.mv = mv

    def __str__(self):
        return f"{self.czujnik}: {self.mv} mV"


def opis_kontrolny():
    return "podgląd kontrolny"


odczyt = Odczyt("A1", 42)
odczyt.__str__ = opis_kontrolny

print("Wywołanie przez instancję:", odczyt.__str__())
print("Konwersja str:", str(odczyt))
print("Wywołanie przez klasę:", type(odczyt).__str__(odczyt))

del odczyt.__str__
print("Po usunięciu atrybutu:", odczyt.__str__())
