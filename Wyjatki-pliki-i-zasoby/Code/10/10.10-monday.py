from datetime import date, timedelta

day = date(2028, 1, 1)
print(day.weekday())
wait = (0 - day.weekday()) % 7
print(day + timedelta(days=wait))
