class SimpleDescriptor:
    def __init__(self, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        setattr(instance, self.private_name, value)


class Panel:
    charge = SimpleDescriptor("charge")

    def __init__(self, charge):
        self.charge = charge


# Użycie (identyczne z zewnątrz!):
panel = Panel(100)
print(panel.charge)  # 100 (uruchamia __get__)
panel.charge = 80    # uruchamia __set__
print(panel.charge)  # 80
