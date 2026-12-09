class Item:
    def __init__(self, price):
        self.price = price

    def __getattr__(self, name):
        if name == "sell_price":
            return self.price / 2
        raise AttributeError(name)

item = Item(100)
print(item.sell_price)  # 50.0
print(hasattr(item, "weight"))  # False
