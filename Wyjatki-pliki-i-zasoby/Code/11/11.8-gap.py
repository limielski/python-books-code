from datetime import UTC, datetime
from zoneinfo import ZoneInfo

zone = ZoneInfo("Europe/Warsaw")
entry = datetime(2026, 3, 29, 2, 30, tzinfo=zone)
point = entry.astimezone(UTC)
back = point.astimezone(zone)
print(entry)
print(back)
print(entry == back)
