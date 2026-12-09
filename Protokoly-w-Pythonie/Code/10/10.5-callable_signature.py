class Adder:
    def __call__(self, a, b):
        return a + b

adder = Adder()
print(callable(adder))  # True
try:
    adder(10)
except TypeError as exc:
    print(type(exc).__name__)  # TypeError
