from datetime import date, timedelta

day = date(2028, 1, 3)
wait = (0 - day.weekday()) % 7
if wait == 0:
    wait = 7
print(day + timedelta(days=wait))
