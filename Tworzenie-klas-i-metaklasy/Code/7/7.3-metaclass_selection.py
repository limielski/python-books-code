class Custom(type):
    pass


class Domain(metaclass=Custom):
    pass


class Ordinary:
    pass


class Product(Domain, Ordinary):
    pass


assert type(Product) is Custom


def factory(name, bases, namespace, *, label):
    return name, namespace["value"], label


class Description(metaclass=factory, label="nagłówek"):
    value = 12


assert Description == ("Description", 12, "nagłówek")
assert type(Description) is tuple
print(type(Product).__name__, Description)
