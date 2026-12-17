from datetime import UTC, datetime

reading = datetime.fromisoformat("2026-10-25T02:30:00+02:00")
point = reading.astimezone(UTC)
print(point.isoformat(timespec="microseconds"))
