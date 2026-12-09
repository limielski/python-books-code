class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @classmethod
    def from_text(cls, text):
        name, price = text.split(":", maxsplit=1)
        return cls(name, int(price))


class CatalogItem(Item):
    pass


item = CatalogItem.from_text("Czujnik:120")
print(type(item).__name__)  # CatalogItem
print(item.price)          # 120
