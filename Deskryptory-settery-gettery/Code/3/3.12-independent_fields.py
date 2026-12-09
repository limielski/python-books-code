class Percent:
    def __init__(self):
        self.binding = None

    def __set_name__(self, owner, name):
        binding = owner, name
        if self.binding is not None and self.binding != binding:
            raise TypeError("każde pole wymaga osobnego deskryptora")
        self.binding = binding
        self.storage_name = f"_{name}"

    def __get__(self, instance, owner=None):
        if instance is None:
            return self
        return getattr(instance, self.storage_name)

    def __set__(self, instance, value):
        if type(value) is not int:
            raise TypeError("procent wymaga int")
        if not 0 <= value <= 100:
            raise ValueError("procent musi należeć do 0–100")
        setattr(instance, self.storage_name, value)


class Panel:
    charge = Percent()
    reserve = Percent()

    def __init__(self, charge, reserve):
        self.charge = charge
        self.reserve = reserve

    @property
    def ready(self):
        return self.charge >= 30


def attach_percent(owner, name):
    field = Percent()
    field.__set_name__(owner, name)
    setattr(owner, name, field)
    return field


def main():
    first, second = Panel(10, 20), Panel(30, 40)
    first.charge = 60
    assert Panel.charge is not Panel.reserve
    assert (first.charge, first.reserve, second.charge, second.reserve) == (60, 20, 30, 40)
    print(vars(first), vars(second))


if __name__ == "__main__":
    main()
