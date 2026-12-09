def inspect(text, records, events):
    events.append(("start", text))
    try:
        try:
            position = int(text)
        except ValueError:
            events.append(("odmowa", text))
            result = None
        else:
            result = int(records[position])
        events.append(("wynik", result))
        return result
    finally:
        events.append(("koniec", text))


events = []
records = {1: "12", 2: "uszkodzone"}
for text in ("1", "x", "2"):
    try:
        print(inspect(text, records, events))
    except ValueError:
        print("Zgłoszono błąd rekordu")
print(events)

for kind in (KeyboardInterrupt, SystemExit):
    try:
        try:
            raise kind("Kontrolowana próba")
        except Exception:
            print("Przechwycono przez Exception")
    except (KeyboardInterrupt, SystemExit) as error:
        print(type(error).__name__, error.args, str(error))
