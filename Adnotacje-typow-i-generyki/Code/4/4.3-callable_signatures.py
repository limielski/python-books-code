from collections.abc import Callable

def read_counter() -> int:
    return 12

def multiply(a: int, b: int) -> int:
    return a * b

def show(message: str) -> None:
    print(message)

reader: Callable[[], int] = read_counter
calculation: Callable[[int, int], int] = multiply
notify: Callable[[str], None] = show
