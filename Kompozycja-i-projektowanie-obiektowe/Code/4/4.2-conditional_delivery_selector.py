class DeliverySelector:
    def __init__(self, mode):
        self.mode = mode

    def select(self, offers):
        if not offers:
            raise ValueError("no offers")
        if self.mode == "cheap":
            return min(offers, key=lambda x: (x[1], x[2]))
        if self.mode == "fast":
            return min(offers, key=lambda x: (x[2], x[1]))
        raise ValueError("unknown mode")
