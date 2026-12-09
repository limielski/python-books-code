def read(text, events):
    try:
        number = int(text)
    except ValueError as error:
        events.append(("rejected", text, type(error).__name__))
        return None
    else:
        events.append(("accepted", text))
        return number


events = []
print(read("0", events))
print(read("brak", events))
print(events)
