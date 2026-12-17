from calendar import monthrange, isleap
from datetime import date

def appointment(year, month, preferred):
    if not 1 <= preferred <= 31:
        raise ValueError("Dzień poza zakresem")
    weekday, count = monthrange(year, month)
    return date(year, month, min(preferred, count))

anchor = date(2028, 1, 31)
print(isleap(anchor.year))
for month in (1, 2, 3, 4):
    print(appointment(anchor.year, month, anchor.day))
