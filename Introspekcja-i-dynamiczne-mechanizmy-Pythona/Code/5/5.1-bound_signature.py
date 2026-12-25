from inspect import signature


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 5.1")


class Printer:
    def write(self, value, *, end=""):
        return str(value) + end


printer = Printer()
function = signature(Printer.write)
method = signature(printer.write)
check(tuple(function.parameters) == ("self", "value", "end"))
check(tuple(method.parameters) == ("value", "end"))
check(method.parameters["end"].default == "")
check(method.bind(12, end=" V").arguments == {"value": 12, "end": " V"})
print("Funkcja klasy:", function)
print("Metoda związana:", method)
