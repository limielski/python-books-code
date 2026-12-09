from typing import reveal_type

def find_price(name: str) -> int | None:
    return {"ulotka": 0}.get(name)

def describe(name: str) -> str:
    price = find_price(name)
    reveal_type(price)
    if price is None:
        return "Brak ceny"
    reveal_type(price)
    return str(price)
