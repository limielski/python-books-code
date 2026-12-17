from datetime import date, datetime

day = date(2028, 1, 2)
print(day.isoformat(), date.fromisoformat(day.isoformat()) == day)
value = datetime(2028, 1, 2, 9, 5, 7, 987654)
for unit in ("microseconds", "milliseconds", "seconds"):
    text = value.isoformat(timespec=unit)
    restored = datetime.fromisoformat(text)
    print(text, restored == value, value - restored)
