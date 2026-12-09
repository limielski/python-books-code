class NeedsPrecision:
    def report(self, precision):
        return f"Wynik: {precision}"


class ReturnsNumber:
    def report(self):
        return 18.5


for meter in (NeedsPrecision(), ReturnsNumber()):
    report = meter.report
    print("Wywoływalny atrybut:", callable(report))
    try:
        result = report()
    except TypeError as error:
        print("Wywołanie:", type(error).__name__)
    else:
        print("Zwrócono napis:", isinstance(result, str))
