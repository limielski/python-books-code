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


@log_action
@mark_control
def sensor_status():
    print("AKCJA: MIERNIK")
    return "Miernik gotowy"


print("GOTOWE")
print("WYNIK:", sensor_status())
