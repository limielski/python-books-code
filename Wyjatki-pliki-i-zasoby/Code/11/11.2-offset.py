from datetime import UTC, datetime, timedelta, timezone

east = timezone(timedelta(hours=1))
a = datetime(2026, 1, 15, 12, tzinfo=UTC)
b = datetime(2026, 1, 15, 13, tzinfo=east)
print(a)
print(b)
print(a == b)
print(b - a)
