from datetime import UTC, datetime

a = "2026-07-15T09:10:00+02:00"
b = "2026-07-15T08:40:00+01:00"
print(a < b)
first = datetime.fromisoformat(a).astimezone(UTC)
second = datetime.fromisoformat(b).astimezone(UTC)
print(first)
print(second)
print(first < second)
