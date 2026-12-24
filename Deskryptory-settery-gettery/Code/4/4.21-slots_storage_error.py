class NonNegative:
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


class Rotor:
    # Ograniczamy pamięć obiektu tylko do atrybutu 'speed' (brak __dict__!)
    __slots__ = ("speed",)
    load = NonNegative()

    def __init__(self, speed, load):
        self.speed = speed
        self.load = load


# Próba utworzenia obiektu kończy się katastrofą:
# b = Rotor(100, 25)
# AttributeError: 'Rotor' object has no attribute '_load' and no __dict__ for setting new attributes
