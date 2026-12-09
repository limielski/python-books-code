def say_ready():
    print("Gotowość")
    return 2


def make_wrapper(action):
    def wrapper():
        return action()

    return wrapper


prepared = make_wrapper(say_ready)
print("Jeszcze nic nie wykonano")
print(prepared())
