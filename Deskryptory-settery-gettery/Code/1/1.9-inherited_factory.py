class Panel:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge

    @classmethod
    def from_text(cls, text):
        name, charge = text.split(":")
        return cls(name, int(charge))


class RemotePanel(Panel):
    def probe(self):
        return f"{self.name} odpowiada!"


panel = RemotePanel.from_text("Panel B:80")
print(type(panel).__name__)  # RemotePanel
print(panel.probe())        # Panel B odpowiada!
