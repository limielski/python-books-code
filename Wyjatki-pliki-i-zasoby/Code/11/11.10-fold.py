from datetime import UTC, datetime
from zoneinfo import ZoneInfo

zone = ZoneInfo("Europe/Warsaw")
first = datetime(2026, 10, 25, 2, 30, tzinfo=zone, fold=0)
second = first.replace(fold=1)
print(first.astimezone(UTC))
print(second.astimezone(UTC))
