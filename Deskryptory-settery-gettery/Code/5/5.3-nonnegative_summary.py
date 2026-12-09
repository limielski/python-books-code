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


class Panel:
    charge = NonNegative()

    def __init__(self, charge):
        self.charge = charge


panel = Panel(100)
panel.charge = 80
print(panel.charge)  # 80
# panel.charge = -5  # ValueError
