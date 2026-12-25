import sys
class Exponent:
    def __rpow__(self, base, modulus=None):
        return pow(base, 3, modulus)

exponent = Exponent()
if sys.version_info >= (3, 14):
    result = pow(2, exponent, 5)
else:
    result = exponent.__rpow__(2, 5)
if result != 3:
    raise AssertionError("Błędna reszta")
print("OK")
