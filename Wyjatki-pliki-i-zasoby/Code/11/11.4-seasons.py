from datetime import UTC, datetime
from zoneinfo import ZoneInfo

warsaw = ZoneInfo("Europe/Warsaw")
winter = datetime(2026, 1, 15, 12, tzinfo=UTC)
summer = datetime(2026, 7, 15, 12, tzinfo=UTC)
print(winter.astimezone(warsaw))
print(summer.astimezone(warsaw))
