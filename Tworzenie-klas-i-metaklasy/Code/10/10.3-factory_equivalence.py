class Intake:
    def __init__(self):
        self.pending = []

    def label(self):
        return "przyjęcie"


class Review:
    def __init__(self):
        self.pending = []

    def label(self):
        return "przegląd"


def fixed():
    return Intake(), Review()


catalog = {"intake": Intake, "review": Review}


def selected(keys):
    return tuple(catalog[key]() for key in keys)


def observe(components):
    return tuple((type(item), item.label(), tuple(item.pending)) for item in components)


a = fixed()
b = selected(("intake", "review"))
assert observe(a) == observe(b) == (
    (Intake, "przyjęcie", ()), (Review, "przegląd", ()),
)
for left, right in zip(a, b):
    assert left is not right and left.pending is not right.pending
a[0].pending.append("S-01")
assert b[0].pending == [] and a[1].pending == []
assert "pending" not in vars(Intake)
assert tuple(x.label() for x in selected(("review",))) == ("przegląd",)
try:
    selected(("unknown",))
except KeyError:
    assert tuple(catalog) == ("intake", "review")
else:
    raise AssertionError("Nieznana konfiguracja powinna zgłosić KeyError")
print([kind.__name__ for kind, _, _ in observe(b)], [x.label() for x in selected(("review",))])
