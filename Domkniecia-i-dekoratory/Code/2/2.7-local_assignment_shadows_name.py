def outer():
    message = "Gotowość"

    def inner():
        print(message)
        message = "Brak danych"

    try:
        inner()
    except UnboundLocalError:
        print("Nie odczytano zewnętrznej nazwy")


outer()
