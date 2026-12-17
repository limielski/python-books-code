from datetime import date

for year in (1900, 2000, 2027, 2028):
    try:
        day = date(year, 2, 29)
    except ValueError:
        print(year, "brak 29 lutego")
    else:
        print(day.year, day.month, day.day)
