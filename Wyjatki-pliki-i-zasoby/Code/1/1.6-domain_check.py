def read_channel(text, channels):
    try:
        number = int(text)
    except ValueError:
        return "bad_number", None

    if not 1 <= number <= len(channels):
        return "out_of_range", None
    return "ok", channels[number - 1]


channels = ["U", "I"]
for text in ("1", "3", "0", "brak"):
    print(text, read_channel(text, channels))
