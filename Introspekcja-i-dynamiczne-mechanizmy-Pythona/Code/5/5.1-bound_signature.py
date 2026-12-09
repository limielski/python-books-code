from inspect import signature


class Printer:
    def write(self, value, *, end=""):
        return str(value) + end


printer = Printer()
function = signature(Printer.write)
method = signature(printer.write)
assert tuple(function.parameters) == ("self", "value", "end")
assert tuple(method.parameters) == ("value", "end")
assert method.parameters["end"].default == ""
assert method.bind(12, end=" V").arguments == {"value": 12, "end": " V"}
print("Funkcja klasy:", function)
print("Metoda związana:", method)
