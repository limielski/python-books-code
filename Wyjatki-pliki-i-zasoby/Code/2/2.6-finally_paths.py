def attempt(text):
    print("Start")
    try:
        number = int(text)
    finally:
        print("Koniec")
    return number


print(attempt("12"))
try:
    attempt("brak")
except ValueError:
    print("Wyjątek nadal widoczny")
