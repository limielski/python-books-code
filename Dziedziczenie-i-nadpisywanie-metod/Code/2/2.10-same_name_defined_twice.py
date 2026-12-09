class Meter:
    def report(self):
        return "Raport ogólny"

    def report(self, digits):
        return f"Raport z dokładnością {digits}"


meter = Meter()
print(meter.report(2))
try:
    meter.report()
except TypeError as error:
    print(type(error).__name__)
