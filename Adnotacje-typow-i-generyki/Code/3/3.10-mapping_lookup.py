from collections.abc import Mapping

def describe_time(values: Mapping[str, int], name: str) -> str:
    duration = values.get(name)
    if duration is None:
        return "Brak pomiaru"
    return f"{name}: {duration} min"
