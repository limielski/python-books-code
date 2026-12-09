class Office:
    def __init__(self):
        self.records = []

    def submit(self, text, mode, number=None):
        if mode == "plain":
            record = text
        elif mode == "numbered":
            if number is None:
                raise ValueError("missing number")
            record = f"{number}: {text}"
        else:
            raise ValueError("unknown mode")
        self.records.append(record)
        return record
