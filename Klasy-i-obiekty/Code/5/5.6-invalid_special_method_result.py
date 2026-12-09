class WadliwyOdczyt:
    def __str__(self):
        return 42

    def __repr__(self):
        return ["A1", 42]


odczyt = WadliwyOdczyt()
for operacja in (str, repr):
    try:
        opis = operacja(odczyt)
    except TypeError as blad:
        print(operacja.__name__, type(blad).__name__)
    else:
        print(opis)
