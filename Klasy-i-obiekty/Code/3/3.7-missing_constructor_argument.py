class Reservoir:
    def __init__(self, label, *, stock, capacity):
        print("Rozpoczęto inicjalizację")
        self.label = label
        self.stock = stock
        self.capacity = capacity


for arguments in ({}, {"count": 90}, {"stock": 90}):
    try:
        reservoir = Reservoir("A1", capacity=120, **arguments)
    except TypeError as error:
        print(type(error).__name__)
    else:
        print(reservoir.label, reservoir.stock, reservoir.capacity)
