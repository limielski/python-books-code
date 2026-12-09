class Item:
    def __init__(self, name, price):
        if price < 0:
            raise ValueError("Cena nie może być ujemna")
        self.name = name
        self.price = float(price)

    @staticmethod
    def valid_discount(percent):
        return 0 <= percent <= 100

    def discount(self, percent):
        if not self.valid_discount(percent):
            raise ValueError("Rabat poza zakresem")
        self.price *= 1 - percent / 100

    @classmethod
    def promotional(cls, name, price, percent):
        item = cls(name, price)
        item.discount(percent)
        return item


class CatalogItem(Item):
    pass


sensor = CatalogItem.promotional("Czujnik", 200, 25)
print(type(sensor).__name__)  # CatalogItem
print(sensor.price)          # 150.0
