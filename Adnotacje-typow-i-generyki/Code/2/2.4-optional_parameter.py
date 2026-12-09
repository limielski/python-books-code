def label(value: str | None) -> str:
    if value is None:
        return "brak"
    return value

def default_label(value: str | None = None) -> str:
    return label(value)
