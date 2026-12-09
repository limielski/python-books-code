class Panel:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge

    @classmethod
    def from_text(cls, text):
        name, charge = text.split(":")
        return cls(name, int(charge))


panel = Panel.from_text("Panel A:40")
print(panel.name)    # Panel A
print(panel.charge)  # 40
