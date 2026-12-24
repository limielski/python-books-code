import inspect


class LoudValue:
    def __get__(self, instance, owner):
        print("  [__get__] Odczyt wartości")
        if instance is None:
            return self
        return 42


class Base:
    inherited = LoudValue()


class Panel(Base):
    charge = LoudValue()

    def recharge(self, amount):
        return amount


def protocol(raw):
    missing = object()
    names = ("__get__", "__set__", "__delete__")
    found = []
    for name in names:
        method = inspect.getattr_static(type(raw), name, missing)
        if method is not missing:
            found.append(name)
    return found


def inspect_class(cls):
    for owner in cls.__mro__:
        if owner is object:
            continue
        print(f"\nAtrybuty zdefiniowane w {owner.__name__}:")
        for name, raw in vars(owner).items():
            if name.startswith("__") and name.endswith("__"):
                continue
            methods = protocol(raw)
            description = ", ".join(methods) or "brak metod protokołu"
            print(f"  {name}: {description}")


inspect_class(Panel)

panel = Panel()
print("\nOdczyt zwykły:")
print(getattr(panel, "charge"))

print("\nOdczyt statyczny:")
raw = inspect.getattr_static(panel, "charge")
print(type(raw).__name__)
