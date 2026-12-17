from datetime import UTC, datetime, timedelta
from zoneinfo import ZoneInfo

zone = ZoneInfo("Europe/Warsaw")
start = datetime(2026, 3, 28, 12, tzinfo=zone)
day = timedelta(days=1)
local = start + day
later = start.astimezone(UTC) + day
print(local)
print(later.astimezone(zone))
print(local.astimezone(UTC) - start.astimezone(UTC))
