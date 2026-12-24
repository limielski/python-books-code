class NonNegative:
    # Python wywoła tę metodę automatycznie w momencie tworzenia klasy Panel!
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if value < 0:
            raise ValueError("Value cannot be negative!")
        setattr(instance, self.private_name, value)


class Panel:
    # Każda nazwa otrzymuje własny deskryptor.
    charge = NonNegative()
    reserve = NonNegative()
    capacity = NonNegative()

    def __init__(self, charge, reserve, capacity):
        self.charge = charge
        self.reserve = reserve
        self.capacity = capacity
