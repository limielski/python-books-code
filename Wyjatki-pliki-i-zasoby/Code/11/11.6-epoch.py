from datetime import UTC, datetime

start = datetime.fromtimestamp(0, UTC)
later = datetime.fromtimestamp(3600, UTC)
print(start)
print(later)
print(later.timestamp())
