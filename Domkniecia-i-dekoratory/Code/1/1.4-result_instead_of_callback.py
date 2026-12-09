def average_temperature():
    return 20.0


def run(action):
    return action()


try:
    print(run(average_temperature()))
except TypeError:
    print("Błąd: przekazano liczbę zamiast funkcji")
