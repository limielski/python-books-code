from datetime import UTC, datetime
from zoneinfo import ZoneInfo

zone = ZoneInfo("Europe/Warsaw")
a = datetime(2026, 10, 25, 2, 30, tzinfo=zone, fold=0)
b = a.replace(fold=1)
print(a == b)
print(b - a)
print(b.astimezone(UTC) - a.astimezone(UTC))
