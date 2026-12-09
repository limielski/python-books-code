minutes: dict[str, int] = {
    "A": 12,
    "B": 8,
}

def find_minutes(name: str) -> int | None:
    return minutes.get(name)
