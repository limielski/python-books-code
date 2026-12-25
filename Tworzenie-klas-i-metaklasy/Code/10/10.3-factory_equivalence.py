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
    factories = [catalog[key] for key in keys]
    return tuple(factory() for factory in factories)


def observe(components):
    return tuple((type(item), item.label(), tuple(item.pending)) for item in components)


a = fixed()
b = selected(("intake", "review"))
fixed_state = observe(a)
selected_state = observe(b)
assert fixed_state == selected_state == (
    (Intake, "przyjęcie", ()), (Review, "przegląd", ()),
)
for left, right in zip(a, b):
    assert left is not right and left.pending is not right.pending
a[0].pending.append("S-01")
assert b[0].pending == [] and a[1].pending == []
assert "pending" not in vars(Intake)
review = selected(("review",))
labels = [item.label() for item in review]
assert labels == ["przegląd"]
try:
    selected(("intake", "unknown"))
except KeyError:
    assert tuple(catalog) == ("intake", "review")
else:
    raise AssertionError("Nieznana konfiguracja powinna zgłosić KeyError")
print([kind.__name__ for kind, _, _ in selected_state], labels)
