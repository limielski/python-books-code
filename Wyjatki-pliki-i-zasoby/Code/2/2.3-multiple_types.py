def read_optional(text):
    try:
        return int(text)
    except (ValueError, TypeError) as error:
        print(type(error).__name__)
        return None


for text in ("12", "brak", None, "0"):
    print(read_optional(text))
