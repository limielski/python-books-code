print("A: start")
from cycle_b import adjust


def base(raw):
    return raw + 2


def reading(raw):
    return adjust(raw)


print("A: ready")
