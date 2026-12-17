from datetime import UTC, datetime

received = datetime.now(UTC)
print(received)
print(received.isoformat())
