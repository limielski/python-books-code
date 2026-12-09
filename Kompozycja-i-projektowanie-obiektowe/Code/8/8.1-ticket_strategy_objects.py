class FullPrice:
    def calculate(self, price):
        return price


class DiscountPrice:
    def calculate(self, price):
        return price * 80 // 100


class TicketCalculator:
    def __init__(self, strategy):
        self.strategy = strategy

    def total(self, price):
        if type(price) is not int:
            raise TypeError("price must be an integer")
        if price < 0:
            raise ValueError("negative price")
        return self.strategy.calculate(price)
