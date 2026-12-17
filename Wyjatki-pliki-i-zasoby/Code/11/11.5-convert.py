from datetime import UTC, datetime
from zoneinfo import ZoneInfo

zone = ZoneInfo("Europe/Warsaw")
source = datetime(2026, 7, 15, 12, tzinfo=UTC)
first = source.replace(tzinfo=zone)
second = source.astimezone(zone)
print(first)
print(second)
print(first.astimezone(UTC))
print(second.astimezone(UTC))
