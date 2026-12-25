def register(catalog, key, cls):
    if key in catalog:
        raise ValueError(f"Zajęty klucz: {key}")
    catalog[key] = cls
    return cls


def decorate(catalog, key):
    def apply(cls):
        return register(catalog, key, cls)
    return apply


local, remote = {}, {}


class Filter:
    pass


register(local, "base", Filter)


@decorate(local, "trim")
class Trim(Filter):
    def apply(self, text):
        return text.strip()


class Helper(Trim):
    pass


register(local, "clean", Trim)
register(remote, "trim", Filter)

try:
    register(local, "trim", Helper)
except ValueError:
    assert local["trim"] is Trim
else:
    raise AssertionError("Duplikat nie powinien się zarejestrować")

assert local == {"base": Filter, "trim": Trim, "clean": Trim}
assert remote == {"trim": Filter}
cleaned = Trim().apply(" A ")
assert cleaned == "A"
print(tuple(local), tuple(remote))
