def mark_control(action):
    print("PRZYGOTOWUJĘ ZNACZNIK")

    def wrapper():
        print("TRYB KONTROLNY")
        return action()

    return wrapper
