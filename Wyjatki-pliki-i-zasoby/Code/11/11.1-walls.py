from datetime import datetime

a = datetime(2026, 1, 15, 12)
b = datetime(2026, 1, 15, 13)
print(b - a)
print(a.tzinfo)
