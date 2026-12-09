def family():
    catalog = {}

    class Base:
        def __init_subclass__(cls, *, key=None, **kwargs):
            super().__init_subclass__(**kwargs)
            if key is not None:
                if key in catalog:
                    raise ValueError("Klucz zajęty")
                catalog[key] = cls

    return Base, catalog


Base, catalog = family()
Other, second = family()


class Trim(Base, key="trim"):
    pass


class Helper(Trim):
    pass


class Remote(Other, key="trim"):
    pass


try:
    class Rejected(Base, key="invalid", argument=True):
        pass
except TypeError:
    assert "invalid" not in catalog
else:
    raise AssertionError("Oczekiwano odrzucenia argumentu")

assert catalog == {"trim": Trim} and second == {"trim": Remote}
assert Helper not in catalog.values()
print(tuple(catalog), tuple(second), catalog["trim"] is not second["trim"])
