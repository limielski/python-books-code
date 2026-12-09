class CelsiusSource:
    def __init__(self, value):
        self.value = value

    def read_celsius(self):
        return self.value


def describe(source):
    value = source.read_celsius()
    return f"{value:.1f} C"


assert describe(CelsiusSource(20.0)) == "20.0 C"
