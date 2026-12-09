class PlainFormat:
    def render(self, text):
        return text


class NumberedFormat:
    def __init__(self, number):
        self.number = number

    def render(self, text):
        if self.number is None:
            raise ValueError("missing number")
        return f"{self.number}: {text}"
