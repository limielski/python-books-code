def parse_reading(text):
    try:
        value = int(text)
    except ValueError:
        return None
    return value


for text in ("0", "brak", " 15 "):
    value = parse_reading(text)
    if value is None:
        print("Brak poprawnej liczby")
    else:
        print(value + 1)
