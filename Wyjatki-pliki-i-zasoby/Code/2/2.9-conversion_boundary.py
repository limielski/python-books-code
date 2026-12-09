def read_value(text, records):
    try:
        position = int(text)
    except ValueError:
        return "Odrzucony wpis", None

    if position not in records:
        return "Brak rekordu", None
    return "Odczyt", int(records[position])


records = {1: "12", 2: "uszkodzone"}
for text in ("1", "x", "3", "2"):
    try:
        print(read_value(text, records))
    except ValueError:
        print("Błąd rekordu poza granicą walidacji wpisu")
print(records)
