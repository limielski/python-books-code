def double(value):
    return value * 2


def make_wrapper(action):
    def wrapper():
        return action()

    return wrapper


wrapped = make_wrapper(double)
try:
    print(wrapped())
except TypeError:
    print("Akcja wymaga argumentu")
