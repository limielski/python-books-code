for text in ("12", "brak", "15"):
    print("Odczyt:", text)
    try:
        value = int(text)
        print("Wartość:", value)
    except ValueError:
        print("Niepoprawna liczba")
    print("Koniec próby")
