from datetime import UTC, datetime
from zoneinfo import ZoneInfo

zone = ZoneInfo("Europe/Warsaw")
note = datetime(2026, 10, 25, 2, 30)
answers = set()

for choice in (0, 1):
    local = note.replace(tzinfo=zone, fold=choice)
    instant = local.astimezone(UTC)
    back = instant.astimezone(zone)
    if back.replace(tzinfo=None) == note:
        answers.add(instant)

print(len(answers))
for instant in sorted(answers):
    print(instant)
