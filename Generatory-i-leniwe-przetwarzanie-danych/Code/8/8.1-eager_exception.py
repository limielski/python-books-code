def numbers():
    return [10, 20, 1 / 0]

try:
    result = numbers()
except ZeroDivisionError:
    print("Błąd obliczeń")
