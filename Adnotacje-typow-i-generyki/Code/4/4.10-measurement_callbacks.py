from collections.abc import Callable, Iterable
from functools import wraps

from sample_lookup import Sample


type Policy = Callable[[int], int]
type Receiver = Callable[[int], None]


def choose_level(available: int, policy: Policy, notify: Receiver) -> int:
    if type(available) is not int:
        raise TypeError("Dostępność musi być liczbą całkowitą")
    if available < 0:
        raise ValueError("Ujemna dostępność")
    if not callable(policy) or not callable(notify):
        raise TypeError("Polityka i odbiorca muszą być wywoływalni")
    result = policy(available)
    if type(result) is not int or not 0 <= result <= available:
        raise ValueError("Wynik polityki poza dziedziną")
    notify(result)
    return result


def first_satisfying(
    samples: Iterable[Sample],
    accept: Callable[[Sample], bool],
) -> Sample | None:
    if not callable(accept):
        raise TypeError("Predykat musi być wywoływalny")
    for sample in samples:
        if accept(sample):
            return sample
    return None


def announced[**P, R](
    function: Callable[P, R],
    begin: Callable[[], None],
) -> Callable[P, R]:
    @wraps(function)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        begin()
        return function(*args, **kwargs)

    return wrapper
