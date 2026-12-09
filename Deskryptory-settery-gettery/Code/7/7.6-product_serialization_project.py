from math import isfinite


class CheckedField:
    def __init__(self, expected_type, *, minimum=None):
        self.expected_type = expected_type
        self.minimum = minimum

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        try:
            return instance.__dict__[self.name]
        except KeyError:
            raise AttributeError(self.name) from None

    def __set__(self, instance, value):
        if type(value) is not self.expected_type:
            raise TypeError(f"{self.name}: zły typ")
        if self.expected_type is float and not isfinite(value):
            raise ValueError(f"{self.name}: wymagana liczba skończona")
        if self.minimum is not None and value < self.minimum:
            raise ValueError(f"{self.name}: za mała wartość")
        instance.__dict__[self.name] = value


class Product:
    name = CheckedField(str)
    price = CheckedField(float, minimum=0.0)
    quantity = CheckedField(int, minimum=0)

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def to_dict(self):
        return {
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


item = Product("Czujnik", 49.9, 3)
print(item.to_dict())
# {'name': 'Czujnik', 'price': 49.9, 'quantity': 3}

copy = Product.from_dict(item.to_dict())
print(copy.price)  # 49.9

try:
    item.quantity = -2
except ValueError as exc:
    print(exc)  # quantity: za mała wartość
