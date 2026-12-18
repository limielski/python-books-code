def log_action(action):
    def wrapper():
        print("START")
        result = action()
        print("KONIEC")
        return result

    return wrapper


def broken():
    print("AKCJA: awaria")
    raise RuntimeError("Brak danych")


try:
    log_action(broken)()
except RuntimeError as error:
    print("Błąd:", error)
