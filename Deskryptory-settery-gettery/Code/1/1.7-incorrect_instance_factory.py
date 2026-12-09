class Panel:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge

    def from_text(self, text):
        name, charge = text.split(":")
        return Panel(name, int(charge))


try:
    Panel.from_text("Panel A:40")
except TypeError as exc:
    print(type(exc).__name__)  # TypeError
