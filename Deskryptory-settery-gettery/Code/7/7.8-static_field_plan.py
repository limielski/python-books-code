from inspect import getattr_static


class Panel:
    def __init__(self, label, charge):
        self.label = label
        self.charge = charge
        self.reads = 0

    @property
    def ready(self):
        self.reads += 1
        return self.charge >= 30


class ServicePanel(Panel):
    ready = False


MISSING = object()


def find_definition(owner, name):
    for base in owner.__mro__:
        if name in vars(base):
            return base, vars(base)[name]
    return None, MISSING


def inspect_field(instance, name):
    owner, definition = find_definition(type(instance), name)
    value = getattr_static(instance, name, MISSING)
    return owner, definition, value


def main():
    panel = Panel("A", 40)
    owner, definition, static = inspect_field(panel, "ready")
    assert owner is Panel and static is definition
    assert panel.reads == 0
    assert panel.ready
    assert panel.reads == 1
    assert inspect_field(ServicePanel("B", 40), "ready") == (ServicePanel, False, False)
    assert inspect_field(panel, "label") == (None, MISSING, "A")
    assert inspect_field(panel, "absent") == (None, MISSING, MISSING)
    print(owner.__name__, type(definition).__name__, panel.reads)


if __name__ == "__main__":
    main()
