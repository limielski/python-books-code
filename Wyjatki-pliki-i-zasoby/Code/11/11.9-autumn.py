from datetime import UTC, datetime
from zoneinfo import ZoneInfo

zone = ZoneInfo("Europe/Warsaw")
a = datetime(2026, 10, 25, 0, 30, tzinfo=UTC)
b = datetime(2026, 10, 25, 1, 30, tzinfo=UTC)
print(a.astimezone(zone))
print(b.astimezone(zone))
