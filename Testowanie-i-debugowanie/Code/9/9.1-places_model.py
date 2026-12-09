class Places:
    def __init__(self, capacity):
        if type(capacity) is not int:
            raise TypeError("capacity must be int")
        if capacity < 0:
            raise ValueError("negative capacity")
        self.free = capacity

    def reserve(self, count):
        if type(count) is not int:
            raise TypeError("count must be int")
        if not 0 < count <= self.free:
            raise ValueError("invalid reservation")
        self.free -= count
