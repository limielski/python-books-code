class Reservoir:
    """Pierwsza wersja definicji."""


original_type = Reservoir
first = Reservoir()


class Reservoir:
    """Druga wersja definicji."""


second = Reservoir()
print(original_type.__name__ == Reservoir.__name__)
print(original_type is Reservoir)
print(type(first) is original_type, type(second) is Reservoir)
print(original_type.__firstlineno__ < Reservoir.__firstlineno__)
print(original_type.__doc__)
print(Reservoir.__doc__)


print(isinstance(first, original_type), isinstance(first, Reservoir))


def define_reservoir():
    class LocalReservoir:
        pass

    return LocalReservoir


left = define_reservoir()
right = define_reservoir()
print(left.__firstlineno__ == right.__firstlineno__, left is right)
