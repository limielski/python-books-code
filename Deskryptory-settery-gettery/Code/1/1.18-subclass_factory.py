class Panel:
    def __init__(self, name):
        self.name = name

    @classmethod
    def from_text(cls, text):
        return cls(text.strip())


class RemotePanel(Panel):
    def __init__(self, name, protocol):
        super().__init__(name)
        self.protocol = protocol

    @classmethod
    def from_text(cls, text):
        name, protocol = text.split(":", maxsplit=1)
        return cls(name, protocol)


panel = RemotePanel.from_text("Panel B:RS-485")
print(panel.name, panel.protocol)  # Panel B RS-485
