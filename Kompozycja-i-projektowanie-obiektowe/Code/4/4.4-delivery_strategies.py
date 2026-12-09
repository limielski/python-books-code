class Cheapest:
    def choose(self, offers):
        return min(offers, key=lambda x: (x[1], x[2]))


class Fastest:
    def choose(self, offers):
        return min(offers, key=lambda x: (x[2], x[1]))
