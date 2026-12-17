from datetime import date, timedelta

first = date(2028, 1, 7)
last = date(2028, 1, 10)
gap = last - first
print(gap, gap.days)
print(first + gap == last)
print(last - timedelta(weeks=1))
print(gap.days + 1)
print(first < last, first == last)
