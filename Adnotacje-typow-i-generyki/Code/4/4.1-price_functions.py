def normal_price(pages: int) -> int:
    return pages * 20


def special_price(pages: int) -> int:
    return pages * 15


def quote(pages: int, rule) -> int:
    return rule(pages)


assert quote(12, normal_price) == 240
assert quote(12, special_price) == 180
