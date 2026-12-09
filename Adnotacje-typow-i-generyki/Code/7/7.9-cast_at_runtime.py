from typing import cast

value: object = "12"
number = cast(int, value)

assert isinstance(number, str)
