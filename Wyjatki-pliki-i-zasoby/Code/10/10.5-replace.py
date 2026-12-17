from datetime import datetime

old = datetime(2028, 1, 2, 9, 5, 0, 5000)
new = old.replace(hour=10)
print(old.date(), old.time())
print(new.hour, new.minute, new.second, new.microsecond)
print(old)
print(new)
