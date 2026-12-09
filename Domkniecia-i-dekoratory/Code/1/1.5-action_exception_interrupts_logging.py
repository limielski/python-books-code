def broken_measurement():
    raise RuntimeError("Brak danych")


def run_with_log(action):
    print("START")
    result = action()
    print("KONIEC")
    return result


try:
    run_with_log(broken_measurement)
except RuntimeError as error:
    print("Błąd:", error)
