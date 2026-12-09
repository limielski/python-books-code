from dataclasses import dataclass
import unicodedata as ud


@dataclass(frozen=True)
class Point:
    number: int
    name: str
    category: str
    combining: int


def describe(label: str) -> tuple[Point, ...]:
    return tuple(
        Point(ord(char), ud.name(char, "<bez nazwy>"), ud.category(char), ud.combining(char))
        for char in label
    )


def canonical_equal(left: str, right: str) -> bool:
    return ud.normalize("NFC", left) == ud.normalize("NFC", right)


def caseless_key(label: str) -> str:
    decomposed = ud.normalize("NFD", label)
    return ud.normalize("NFD", decomposed.casefold())
