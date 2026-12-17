def read_value(text, events):
    events.append(("start", text))
    try:
        number = int(text)
    except ValueError:
        events.append(("rejected", text))
        return None
    else:
        events.append(("accepted", number))
        return number
    finally:
        events.append(("end", text))


events = []
for text in ("0", "brak", "12"):
    print(read_value(text, events))
print(events)
