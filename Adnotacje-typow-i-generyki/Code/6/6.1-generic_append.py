from typing import TypeVar

T = TypeVar("T")

def append_value(values: list[T], value: T) -> T:
    values.append(value)
    return value

names: list[str] = []
times: list[int] = []

append_value(names, "Wydruk")
append_value(times, 12)
