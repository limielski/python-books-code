def log_action(action):
    """Zwróć funkcję logującą wywołanie bezargumentowej akcji."""
    def wrapper():
        print(f"START {action.__name__}")
        result = action()
        print(f"KONIEC {action.__name__}")
        return result

    return wrapper


def demonstrate_replacement():
    def sensor_status():
        print("AKCJA: sprawdzam miernik")
        return "Miernik gotowy"

    original = sensor_status
    sensor_status = log_action(sensor_status)

    print("Zastąpiono funkcję:", sensor_status is not original)
    print("Nazwa opakowania:", sensor_status.__name__)
    print("Wynik:", sensor_status())


demonstrate_replacement()
