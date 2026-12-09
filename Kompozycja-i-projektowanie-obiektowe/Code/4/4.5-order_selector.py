class OrderSelector:
    def __init__(self, strategy):
        self.strategy = strategy

    def select(self, offers):
        if not offers:
            raise ValueError("no offers")
        result = self.strategy.choose(offers)
        if not any(result is offer for offer in offers):
            raise ValueError("unknown offer")
        return result
