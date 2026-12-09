class ComposedReport:
    def __init__(self, header=None, footer=None):
        self.header = header
        self.footer = footer

    def render(self, body):
        parts = []
        if self.header is not None:
            parts.append(self.header.render())
        parts.append(body)
        if self.footer is not None:
            parts.append(self.footer.render())
        return "\n".join(parts)
