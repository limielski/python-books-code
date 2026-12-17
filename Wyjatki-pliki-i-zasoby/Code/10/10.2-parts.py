from datetime import date, time, datetime

day = date(2028, 1, 2)
start = time(9, 30)
print(day)
print(start)
print(datetime.combine(day, start))
