def read_limit(settings, key):
    text = settings[key]
    try:
        limit = int(text)
    except ValueError as error:
        raise ValueError(f"{key}: invalid limit") from error
    if limit < 0:
        raise ValueError(f"{key}: negative limit")
    return limit


settings = {"a": "0", "b": "brak", "c": "-2"}
for key in ("a", "b", "c", "d"):
    try:
        print(key, read_limit(settings, key))
    except (ValueError, KeyError) as error:
        print(type(error).__name__, type(error.__cause__).__name__)
