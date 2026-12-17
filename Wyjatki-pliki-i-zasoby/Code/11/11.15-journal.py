from datetime import UTC, datetime

records = [
    ("A", "2026-10-25T02:30:00+01:00"),
    ("B", "2026-10-25T01:00:00+00:00"),
    ("A", "2026-10-25T02:30:00+02:00"),
]

events = []
for name, text in records:
    moment = datetime.fromisoformat(text)
    if moment.tzinfo is None:
        raise ValueError("Brak przesunięcia")
    events.append((moment.astimezone(UTC), name))

for moment, name in sorted(events):
    print(moment.isoformat(), name)
