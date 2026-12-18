def log_action(action):
    print("PRZYGOTOWUJĘ LOG")

    def wrapper():
        print("START")
        result = action()
        print("KONIEC")
        return result

    return wrapper


def mark_control(action):
    print("PRZYGOTOWUJĘ ZNACZNIK")

    def wrapper():
        print("TRYB KONTROLNY")
        return action()

    return wrapper


@mark_control
@log_action
def control_status():
    print("AKCJA: KONTROLA")
    return "Kontrola zakończona"


print("GOTOWE")
print("WYNIK:", control_status())
