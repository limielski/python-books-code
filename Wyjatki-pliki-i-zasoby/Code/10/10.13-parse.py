from datetime import datetime

pattern = "%d.%m.%Y"
for text in ("02.01.2028", "2.1.2028", "31.04.2028", "01/02/2028"):
    try:
        day = datetime.strptime(text, pattern).date()
    except ValueError:
        print(text, "nie można odczytać")
    else:
        print(day, day.strftime(pattern) == text)
