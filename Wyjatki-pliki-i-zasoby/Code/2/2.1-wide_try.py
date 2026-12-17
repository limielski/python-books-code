def wide_read(text, correction):
    try:
        reading = int(text)
        return reading + int(correction)
    except ValueError:
        return None


def narrow_read(text, correction):
    try:
        reading = int(text)
    except ValueError:
        return None
    return reading + int(correction)


print(wide_read("12", "brak"))
print(narrow_read("brak", "3"))
try:
    narrow_read("12", "brak")
except ValueError:
    print("Błędna poprawka, nie błędny odczyt")
print(narrow_read("12", "3"))
