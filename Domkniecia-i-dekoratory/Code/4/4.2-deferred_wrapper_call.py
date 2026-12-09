def log_action(action):
    """Zwróć funkcję logującą wywołanie bezargumentowej akcji."""
    def wrapper():
        print(f"START {action.__name__}")
        result = action()
        print(f"KONIEC {action.__name__}")
        return result

    return wrapper


def read_temperature():
    print("AKCJA: odczytuję temperaturę")
    return 20


def demonstrate_wrapper():
    wrapped = log_action(read_temperature)
    print("Opakowanie utworzone")
    print("Wynik:", wrapped())


demonstrate_wrapper()
