from datetime import date

def report(records, today):
    rows = []
    for name, due in records:
        delta = (due - today).days
        rows.append((due, name, delta))
    return sorted(rows)

items = [("B", date(2028, 1, 2)), ("A", date(2027, 12, 31)),
         ("D", date(2028, 1, 2)), ("C", date(2028, 1, 1))]
for due, name, days in report(items, date(2028, 1, 1)):
    print(due, name, days)
