from .. import label
from .north import adjust


def reading(raw):
    return label, adjust(raw)
