class Panel:
    def ordinary(self):
        return "Zwykła metoda: mam obiekt " + type(self).__name__

    @classmethod
    def from_class(cls):
        return "Metoda klasowa: mam klasę " + cls.__name__

    @staticmethod
    def add(a, b):
        return a + b


panel = Panel()
print(panel.ordinary())     # Zwykła metoda: mam obiekt Panel
print(Panel.from_class()) # Metoda klasowa: mam klasę Panel
print(panel.add(2, 3))     # 5
