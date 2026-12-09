def log_action(action):
    print("PRZYGOTOWUJĘ LOG")

    def wrapper():
        print("START")
        result = action()
        print("KONIEC")
        return result

    return wrapper


@log_action
def measurement_at():
    print("ODCZYT POMIARU")
    return 20

print("PO DEFINICJI")
print("WYNIK:", measurement_at())
