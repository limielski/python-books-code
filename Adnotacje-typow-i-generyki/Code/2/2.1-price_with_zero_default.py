prices = {"zeszyt": 450, "ulotka": 0}

def find_price(name: str) -> int:
    return prices.get(name, 0)
