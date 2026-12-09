class Meter:
    def report(self, *, precision=1):
        return f"{21.26:.{precision}f}"


class RequiredPrecision(Meter):
    def report(self, *, precision):
        return f"{21.26:.{precision}f}"


class RenamedPrecision(Meter):
    def report(self, *, digits=1):
        return f"{21.26:.{digits}f}"


print(Meter().report(), Meter().report(precision=2))

try:
    RequiredPrecision().report()
except TypeError as error:
    print("Pominięta wartość:", type(error).__name__)

try:
    RenamedPrecision().report(precision=2)
except TypeError as error:
    print("Dawna nazwa argumentu:", type(error).__name__)
