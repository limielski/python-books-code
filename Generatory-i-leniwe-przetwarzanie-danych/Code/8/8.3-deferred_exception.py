def numbers():
    yield 10
    yield 20
    yield 1 / 0

try:
    stream = numbers()
    print("Generator utworzony")
except ZeroDivisionError:
    print("Błąd obliczeń")
