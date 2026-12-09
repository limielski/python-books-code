class Kolo:
    def __init__(self, promien):
        self.promien = promien  # Zwykłe, publiczne pole!

    @property
    def srednica(self):
        # Odczyt wylicza wartość z publicznego pola
        return self.promien * 2

    @srednica.setter
    def srednica(self, nowa_srednica):
        # Zapis modyfikuje publiczne pole
        self.promien = nowa_srednica / 2

k = Kolo(5)
print(k.srednica)  # 10 (wyliczone w locie)
k.srednica = 20    # setter zmienia k.promien na 10
print(k.promien)   # 10.0
