def parse_pages(value: int | str) -> int:
    if isinstance(value, str):
        return int(value)
    return value

assert parse_pages("12") == 12
assert parse_pages(12) == 12
