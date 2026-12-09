class InvalidReservoir:
    def __init__(self, label):
        self.label = label
        return self


class Reservoir:
    def __init__(self, label):
        self.label = label


try:
    InvalidReservoir("A1")
except TypeError as error:
    print(type(error).__name__)

reservoir = Reservoir("A1")
print(type(reservoir) is Reservoir, reservoir.label)
