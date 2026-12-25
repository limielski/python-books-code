from dataclasses import dataclass


@dataclass(frozen=True)
class Change:
    code: str
    delta: int

    def __post_init__(self):
        if type(self.code) is not str or not self.code.strip():
            raise ValueError("Brak kodu części")
        if type(self.delta) is not int or self.delta == 0:
            raise ValueError("Zmiana musi być niezerową liczbą całkowitą")


@dataclass(frozen=True)
class Ledger:
    stock: tuple[tuple[str, int], ...] = ()
    events: tuple[Change, ...] = ()

    def apply(self, event: Change) -> "Ledger":
        counts = dict(self.stock)
        remaining = counts.get(event.code, 0) + event.delta
        if remaining < 0:
            return self
        if remaining == 0:
            counts.pop(event.code, None)
        else:
            counts[event.code] = remaining
        return Ledger(tuple(sorted(counts.items())), self.events + (event,))


def stock_from_parts(parts):
    # Migawka sprawdziła już typy, nieujemne liczby i unikatowość kodów.
    return tuple(sorted((p.code, p.count) for p in parts if p.count != 0))


def validate_replay(saved: Ledger) -> Ledger:
    if type(saved.stock) is not tuple or any(
        type(item) is not tuple or len(item) != 2
        or type(item[0]) is not str or type(item[1]) is not int
        for item in saved.stock
    ):
        raise ValueError("Niepoprawne typy pozycji zapasu")
    if type(saved.events) is not tuple or any(type(event) is not Change for event in saved.events):
        raise ValueError("Niepoprawny dziennik")
    state = Ledger()
    for event in saved.events:
        updated = state.apply(event)
        if updated is state:
            raise ValueError("Dziennik zawiera odrzuconą operację")
        state = updated
    if state.stock != saved.stock:
        raise ValueError("Stan nie wynika z dziennika")
    return state


initial = Ledger()
refused = initial.apply(Change("B", -1))
if refused is not initial:
    raise AssertionError("Wydanie z pustego magazynu zmieniło stan")
accepted = initial.apply(Change("B", 3)).apply(Change("A", 1))
after = accepted.apply(Change("B", -2))
if after.stock != (("A", 1), ("B", 1)) or len(after.events) != 3:
    raise AssertionError("Niewłaściwy stan lub historia po wydaniu")
if accepted.stock != (("A", 1), ("B", 3)):
    raise AssertionError("Wydanie zmieniło wcześniejszy stan")
refused = after.apply(Change("B", -2))
last = after.apply(Change("B", -1))
if refused is not after or last.stock != (("A", 1),):
    raise AssertionError("Sprawdź odmowę i wydanie ostatniej sztuki")
replayed = validate_replay(after)
if replayed != after:
    raise AssertionError("Odtworzenie zmieniło ewidencję")
for inconsistent in (
    Ledger((("A", 2), ("B", 1)), after.events),
    Ledger(after.stock, (Change("B", -1),) + after.events),
    Ledger((("A", True), ("B", 1)), after.events),
):
    try:
        validate_replay(inconsistent)
    except ValueError as error:
        print(error)
    else:
        raise AssertionError("Stan powinien zostać odrzucony")
