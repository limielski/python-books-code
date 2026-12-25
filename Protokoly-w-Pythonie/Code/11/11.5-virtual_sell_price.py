class Item:
    def __init__(self, price):
        self.price = price

    def __getattr__(self, name):
        if name == "sell_price":
            return self.price / 2
        raise AttributeError(name)

item = Item(101)
print(item.sell_price)  # 50.5
item.price = 80
print(item.sell_price)  # 40.0
print(hasattr(item, "weight"))  # False
