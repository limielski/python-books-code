from datetime import date

for number, text in enumerate(["2027-12-31", "2028-02-30"], 1):
    try:
        due = date.fromisoformat(text)
    except ValueError:
        print("Błędny termin w wierszu", number)
    else:
        print(due)
