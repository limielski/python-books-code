def log_action(action):
    def wrapper():
        print("START")
        value = action()
        print("KONIEC")
        return value

    return wrapper


def first():
    return 1


def second():
    return 2


a = log_action(first)
b = log_action(second)
print(a())
print(b())
