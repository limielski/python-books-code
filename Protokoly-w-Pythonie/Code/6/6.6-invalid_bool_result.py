class Broken:
    def __bool__(self):
        return 1  # Niepoprawnie: to int, nie bool

try:
    print(bool(Broken()))
except TypeError as exc:
    print(type(exc).__name__)  # TypeError
