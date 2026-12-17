from datetime import UTC, datetime, timedelta
from zoneinfo import ZoneInfo

zone = ZoneInfo("Europe/Warsaw")
before = datetime(2026, 3, 29, 0, 59, tzinfo=UTC)
after = before + timedelta(minutes=1)
print(before.astimezone(zone))
print(after.astimezone(zone))
print(after - before)
