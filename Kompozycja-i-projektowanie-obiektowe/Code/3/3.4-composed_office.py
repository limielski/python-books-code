class ComposedOffice:
    def __init__(self):
        self.records = []

    def submit(self, text, formatter):
        record = formatter.render(text)
        self.records.append(record)
        return record
