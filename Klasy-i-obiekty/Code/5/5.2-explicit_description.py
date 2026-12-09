class Odczyt:
    def __init__(self, czujnik, mv):
        self.czujnik = czujnik
        self.mv = mv

    def opis(self):
        return f"{self.czujnik}: {self.mv} mV"


odczyt = Odczyt("A1", 42)
opis = odczyt.opis()
print("Panel:", opis)
print(odczyt)
